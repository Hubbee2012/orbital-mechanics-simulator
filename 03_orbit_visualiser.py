import math
import matplotlib.pyplot as plt
import matplotlib.patches as patches

dt = 1.0
num_steps = 5000

mu_earth = 3.986004418e14
r_earth = 6371000

altitude_m = 400000
orbital_r = r_earth + altitude_m

x = orbital_r
y = 0.0
vx = 0.0
vy = (mu_earth / orbital_r) ** 0.5

x_history = []
y_history = []

for step in range(num_steps):
    r = math.sqrt(x**2 + y**2)

    ax = -mu_earth * x / r**3
    ay = -mu_earth * y / r**3

    vx += ax * dt
    vy += ay * dt

    x += vx * dt
    y += vy * dt

    x_history.append(x)
    y_history.append(y)

plt.figure(figsize=(8, 8))

plt.plot(
    [pos / 1000 for pos in x_history],
    [pos / 1000 for pos in y_history],
    label="Spacecraft trajectory"
)

plt.xlabel("X Position (km)")
plt.ylabel("Y Position (km)")

plt.title("Simulated Spacecraft Orbit")

earth = patches.Circle(
    (0, 0),
    r_earth / 1000,
    color="deepskyblue",
    alpha=0.7,
    label="Earth"
)

plt.gca().add_patch(earth)
plt.axis("equal")
plt.grid(True)
plt.legend(loc="upper left", bbox_to_anchor=(1.02, 1))
plt.tight_layout()

plt.show() 