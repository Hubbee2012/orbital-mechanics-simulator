# Orbital Mechanics Simulator

A 4-stage Python physics project modeling circular orbits and numerical integration around Earth and other solar system bodies.

## Project Progression
1. **`orbit_calculator.py`** – Calculates orbital velocity and period for 11 celestial bodies using user-validated altitude inputs.
2. **`euler_cromer_sim.py`** – Simulates 2D orbital motion over time using the Euler-Cromer method while tracking radial error and energy drift.
3. **`static_orbit_plot.py`** – Plots the spacecraft's trajectory around Earth using `matplotlib`.
4. **`interactive_simulator.py`** – Real-time interactive simulation featuring an altitude slider, live telemetry readout, and time-warp controls (`1x` to `500x`).

## Requirements & How to Run
```bash
pip install matplotlib
python3 interactive_simulator.py
```
