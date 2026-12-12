import math
import time

dt = 1.0
num_steps = 1000
live_output = True

mu_earth = 3.986004418e14
r_earth = 6371000

altitude_m = 400000
orbital_r = r_earth + altitude_m

initial_e = -mu_earth / (2 * orbital_r)

x = orbital_r
y = 0.0
vx = 0.0
vy = math.sqrt(mu_earth / orbital_r)
max_radial_e_km = 0.0
max_energy_drift = 0.0

print()
print("\033[1;33mSTARTING EULER-CROMER ORBITAL SIMULATION...\033[0m")
time.sleep(2)
print()

if num_steps <= 0:
    raise ValueError("Number of steps must be positive")

for step in range(num_steps):
    geocentric_r_m = math.sqrt(x**2 + y**2)

    ax_mss = -(mu_earth*x/geocentric_r_m**3)
    ay_mss = -(mu_earth*y/geocentric_r_m**3)

    vx = vx + ax_mss*dt
    vy = vy + ay_mss*dt
    x = x + vx*dt
    y = y + vy*dt

    v_mag_ms = math.sqrt(vx**2 + vy**2)
    v_mag_kms = v_mag_ms / 1000

    geocentric_r_m = math.sqrt(x**2 + y**2)
    geocentric_r_km = geocentric_r_m / 1000

    ax_mss = -(mu_earth*x/geocentric_r_m**3)
    ay_mss = -(mu_earth*y/geocentric_r_m**3)

    pos_x_km = x / 1000
    pos_y_km = y / 1000

    radial_e_km = abs(geocentric_r_m - orbital_r)/1000
    max_radial_e_km = max(max_radial_e_km, radial_e_km)

    orbital_e = (v_mag_ms**2/2)-(mu_earth/geocentric_r_m)

    energy_drift = abs(orbital_e - initial_e)
    max_energy_drift = max(max_energy_drift, energy_drift)

    message = (
        f"Pos: ({pos_x_km:.1f}, {pos_y_km:.1f}) km | "
        f"Vel: {v_mag_kms:.3f} km/s | "
        f"Acc: ({ax_mss:.3f}, {ay_mss:.3f}) m/s² | "
        f"Dis: {geocentric_r_km:.3f} km | "
        f"Δ R: {radial_e_km:.3f} km | "
        f"Simulated Time: {dt*(step+1):.1f} s"
    )

    print(message, end="\r")

    if live_output:
        time.sleep(0.01)

print("\033[K", end="")
print(f"Results: {message}")
print(f"Maximum radial error: {max_radial_e_km:.3f} km")
print(f"Theoretical Initial Energy (ε0): {initial_e:.3f} J/kg")
print(f"Final Simulated Orbital Energy (ε): {orbital_e:.3f} J/kg")
print(f"Absolute Energy Drift: {energy_drift:.3f} J/kg")
print(f"Maximum Energy Drift: {max_energy_drift:.3f} J/kg")
print()


