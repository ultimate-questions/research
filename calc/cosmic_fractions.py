"""How much of the ordinary matter in the observable universe is Earth and how much is life.

Prints JSON. Inputs and where they come from are listed below so the numbers can be checked.
"""
import json
import math

# Inputs
OMEGA_B_H2 = 0.0224          # physical baryon density (r-planck-baryon-density)
H = 0.674                    # Hubble constant / 100 km/s/Mpc (r-planck-baryon-density)
RADIUS_GLY = 46.5            # comoving radius of the observable universe, 10^9 light years
EARTH_MASS_KG = 5.972e24     # IAU nominal value
BIOMASS_CARBON_KG = 550e12   # 550 Gt of carbon (r-biomass-carbon)

# Constants
G = 6.67430e-11              # m^3 kg^-1 s^-2
MPC_M = 3.0856775814913673e22
LIGHT_YEAR_M = 9.4607304725808e15

h0 = 100e3 * H / MPC_M                               # s^-1
rho_crit = 3 * h0 ** 2 / (8 * math.pi * G)           # kg m^-3
rho_baryon = rho_crit * OMEGA_B_H2 / H ** 2
radius = RADIUS_GLY * 1e9 * LIGHT_YEAR_M
volume = 4.0 / 3.0 * math.pi * radius ** 3
baryon_mass = rho_baryon * volume

print(json.dumps({
    "critical_density_kg_m3": rho_crit,
    "baryon_mass_kg": baryon_mass,
    "earth_fraction": EARTH_MASS_KG / baryon_mass,
    "life_carbon_fraction": BIOMASS_CARBON_KG / baryon_mass,
}))
