import math

planets = {
    "Mercury": {"radius": 2439700, "mu": 2.2031868551e13},
    "Venus": {"radius": 6051800, "mu": 3.24858592e14},
    "Earth": {"radius": 6371000, "mu": 3.986004418e14},
    "Moon": {"radius": 1737400, "mu": 4.902800066e12},
    "Mars": {"radius": 3389500, "mu": 4.2828375816e13},
    "Ceres": {"radius": 469700, "mu": 6.26284e10},
    "Jupiter": {"radius": 69911000, "mu": 1.267127641e17},
    "Saturn": {"radius": 58232000, "mu": 3.79405848418e16},
    "Uranus": {"radius": 25362000, "mu": 5.7945564e15},
    "Neptune": {"radius": 24622000, "mu": 6.83652710058e15},
    "Pluto": {"radius": 1188300, "mu": 8.693e11},
}

def calculate_orbit(mu, radius, altitude_km):
    altitude_m = altitude_km * 1000
    orbital_r = altitude_m + radius
    orbital_v = math.sqrt(mu / orbital_r)
    orbital_t = 2 * math.pi * math.sqrt(orbital_r**3 / mu)
    return orbital_v, orbital_t

print("------------------")

while True:
    planet = input("Enter name of planet orbiting ").capitalize()
    if planet in planets:
        break
    print("Error: Input must be a known celestial body ")

while True:
    try:
        
        altitude_km = float(input('Enter orbital altitude in kilometers '))

        if math.isnan(altitude_km) or math.isinf(altitude_km):
            print("Error: Input cannot be NaN or Infinity. Please enter a real number.")
            continue

        if altitude_km <= 0:
            print(f"Error: Altitude can not be at or below the surface of {planet}.")
            continue

        break

    except ValueError:
        print("Error: Invalid entry. Please enter a valid number.")

orbital_v, orbital_t = calculate_orbit(
    planets[planet]["mu"],
    planets[planet]["radius"],
    altitude_km
)

print("------------------")
print("Orbiting:", planet)
print(f"Orbital Speed: {orbital_v/1000:.3f} km/s")
print(f"Orbital Period: {orbital_t/60:.3f} min")  
print("------------------")




