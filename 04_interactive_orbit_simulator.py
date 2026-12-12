import matplotlib
matplotlib.use("TkAgg")

import time
import math
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.widgets import Slider, Button
from matplotlib.animation import FuncAnimation

dt = 0.2
sim_steps_per_frame = 5
mu_earth = 3.986004418e14
r_earth = 6371000

altitude_m = 400000
mass_kg = 500.0

orbital_r = r_earth + altitude_m

x = orbital_r
y = 0.0
vx = 0.0
vy = math.sqrt(mu_earth / orbital_r)

time_accumulator = 0.0
last_real_time = time.perf_counter()
elapsed_time = 0.0
running = False

x_history = []
y_history = []

plt.style.use('dark_background')
fig, ax = plt.subplots(facecolor="#0A0C0D", figsize=(9, 8))
ax.set_facecolor("#0A0C0D")
plt.subplots_adjust(bottom=0.28, right=0.78)

ax.set_title("Interactive Orbital Simulator")
ax.set_xlabel("X Position (km)")
ax.set_ylabel("Y Position (km)")

ax.set_aspect("equal")
ax.grid(True, color="#10253F", linestyle="-", linewidth=0.8, zorder=0)

view_radius_km = 10000
ax.set_xlim(-view_radius_km, view_radius_km)
ax.set_ylim(-view_radius_km, view_radius_km)

earth = patches.Circle(
    (0, 0),
    r_earth / 1000,
    color="#287AB8",
    alpha=0.7,
    label="Earth",
    zorder=2
)

ax.add_patch(earth)

atmosphere = patches.Circle(
    (0, 0),
    (r_earth + 100_000) / 1000,
    fill=False,
    edgecolor="#48BFFF",
    linewidth=1.5,
    alpha=0.8,
    linestyle="--",
    label="Atmosphere (~100 km)",
    zorder=2
)

ax.add_patch(atmosphere)

trajectory, = ax.plot(
    [x / 1000],
    [y / 1000],
    color="#D3D3D3",
    label="Trajectory",
    zorder=3
)

spacecraft, = ax.plot(
    [x / 1000],
    [y / 1000],
    color="#FFFF00",
    marker="o",
    markersize=6,
    linestyle="",
    label="Spacecraft",
    zorder=4
)

telemetry_text = fig.text(
    0.745,
    0.5,
    "",
    ha="left",
    va="top",
    family="monospace",
    fontsize=8,
    color="#FFFFFF",
    bbox=dict(
        boxstyle="round,pad=0.6",
        facecolor="#111820",
        edgecolor="#287AB8",
        linewidth=1.2
    )
)


def update_telemetry():
    radius = math.sqrt(x**2 + y**2)
    speed = math.sqrt(vx**2 + vy**2)

    ax_gravity = -mu_earth * x / radius**3
    ay_gravity = -mu_earth * y / radius**3
    acceleration = math.sqrt(
        ax_gravity**2 + ay_gravity**2
    )

    altitude = radius - r_earth
    orbital_period = 2 * math.pi * math.sqrt(
        radius**3 / mu_earth
    )

    telemetry_text.set_text(
        "LIVE TELEMETRY DATA\n"
        "------------------\n"
        f"Speed:           {speed / 1000:7.3f} km/s\n"
        f"Acceleration:    {acceleration:7.3f} m/s²\n"
        f"Altitude:        {altitude / 1000:7.1f} km\n"
        f"Radius:          {radius / 1000:7.1f} km\n"
        f"Vx:              {vx / 1000:7.3f} km/s\n"
        f"Vy:              {vy / 1000:7.3f} km/s\n"
        f"Simulation Time: {elapsed_time / 60:7.2f} min\n"
        f"Period:          {orbital_period / 60:7.2f} min"
    )

ax.legend(loc="upper left", bbox_to_anchor=(1.02, 1), facecolor="#111820", edgecolor="#1E6091")


altitude_slider_ax = plt.axes([0.18, 0.12, 0.5, 0.03])
altitude_slider_ax.set_facecolor("#0A0C0D")

altitude_slider = Slider(
    altitude_slider_ax,
    "Altitude (km)",
    200,
    2000,
    valinit=400,
    color="#287AB8",
    track_color="#24313D",
    initcolor="none",
    handle_style={
        "facecolor": "#FFFFFF",
        "edgecolor": "#287AB8",
        "size": 11
    }
)

def change_altitude(value):
    global altitude_m, orbital_r
    global x, y, vx, vy, elapsed_time
    global time_accumulator

    altitude_m = value * 1000
    orbital_r = r_earth + altitude_m

    x = orbital_r
    y = 0.0
    vx = 0.0
    vy = math.sqrt(mu_earth / orbital_r)

    elapsed_time = 0.0
    time_accumulator = 0.0

    x_history.clear()
    y_history.clear()

    trajectory.set_data([], [])
    spacecraft.set_data([x / 1000], [y / 1000])

    update_telemetry()

    fig.canvas.draw_idle()


altitude_slider.on_changed(change_altitude)

def update(frame):
    global x, y, vx, vy, elapsed_time
    global time_accumulator, last_real_time

    # Measure actual real-world time between frames
    current_time = time.perf_counter()
    real_dt = current_time - last_real_time
    last_real_time = current_time

    # Prevent a long pause from triggering an enormous catch-up
    real_dt = min(real_dt, 0.1)

    if running:
        # Speed levels now represent simulation speed multipliers
        simulation_speed = speed_levels[speed_index]
        time_accumulator += real_dt * simulation_speed

        # Always use the fixed physics timestep
        while time_accumulator >= dt:
            radius = math.sqrt(x**2 + y**2)

            ax_gravity = -mu_earth * x / radius**3
            ay_gravity = -mu_earth * y / radius**3

            vx += ax_gravity * dt
            vy += ay_gravity * dt

            x += vx * dt
            y += vy * dt

            elapsed_time += dt
            time_accumulator -= dt

            x_history.append(x / 1000)
            y_history.append(y / 1000)

        trajectory.set_data(x_history, y_history)
        spacecraft.set_data([x / 1000], [y / 1000])

    update_telemetry()

    return trajectory, spacecraft

animation = FuncAnimation(
    fig,
    update,
    interval=50,
    blit=False,
    cache_frame_data=False
)

button_ax = plt.axes([0.74, 0.68, 0.14, 0.055])

start_button = Button(
    button_ax,
    "Start",
    color="#24313D",
    hovercolor="#287AB8"
)

speed_text = fig.text(
    0.81,
    0.62,
    "SIM SPEED\n1.0 s/frame",
    color="#FFFFFF",
    ha="center",
    va="center",
    fontsize=10
)

minus_ax = plt.axes([0.76, 0.54, 0.045, 0.045])
plus_ax = plt.axes([0.815, 0.54, 0.045, 0.045])

slower_button = Button(
    minus_ax,
    "−",
    color="#24313D",
    hovercolor="#287AB8"
)

faster_button = Button(
    plus_ax,
    "+",
    color="#24313D",
    hovercolor="#287AB8"
)

speed_levels = [1, 2, 5, 10, 20, 50, 100, 200, 500]
speed_index = 2

def update_speed_display():
    speed = speed_levels[speed_index]

    speed_text.set_text(
        f"SIM SPEED\n{speed}x real time"
    )

def change_speed(direction):
    global speed_index

    speed_index = max(
        0,
        min(len(speed_levels) - 1, speed_index + direction)
    )

    update_speed_display()
    fig.canvas.draw_idle()

def slower(event):
    change_speed(-1)

def faster(event):
    change_speed(1)

def toggle_running(event):
    global running

    running = not running

    if running:
        start_button.label.set_text("Pause")
    else:
        start_button.label.set_text("Start")

    fig.canvas.draw_idle()

slower_button.on_clicked(slower)
faster_button.on_clicked(faster)
start_button.on_clicked(toggle_running)

update_speed_display()
update_telemetry()

print("Matplotlib backend:", plt.get_backend())
print("Matplotlib version:", plt.matplotlib.__version__)

plt.show()