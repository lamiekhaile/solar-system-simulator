"""Planet module for the Solar System project.

Defines the Planet class, which represents a planet and provides
methods to compute orbital speed, surface gravity, and habitability.
"""

from math import pi


class Planet:
    """Represent a planet in a solar system.

    Attributes:
        name (str): Name of the planet.
        mass (float): Mass of the planet in kilograms.
        radius (float): Radius of the planet in kilometers.
        distance_from_sun (float): Distance from the sun in million kilometers.
        orbital_period (float): Orbital period in days.

    """

    def __init__(self, name, mass, radius, distance, period):
        """Initialize a Planet object.

        Args:
            name (str): Name of the planet.
            mass (float): Mass in kilograms.
            radius (float): Radius in kilometers.
            distance (float): Distance from the sun in million kilometers.
            period (float): Orbital period in days.

        """
        self.name = name
        self.mass = mass
        self.radius = radius
        self.distance_from_sun = distance
        self.orbital_period = period


    def get_info(self):
        """Return a dictionary of key planet information.

        Returns:
            dict: A dictionary containing planet data including
                  mass, distance, orbital speed, and surface gravity.

        """
        return {
            'name': self.name,
            'mass': self.mass,
            'radius': self.radius,
            'distance_from_sun': self.distance_from_sun,
            'orbital_period': self.orbital_period,
            'orbital_speed': self.calculate_orbital_speed(),
            'surface_gravity': self.calculate_surface_gravity()
        }

    def planet_type(self):
        """Determine the type of planet based on mass and radius.

        Returns:
            str: 'Terrestrial', 'Gas Giant', or 'Unknown'.

        """
        if 1e23 < self.mass < 5e25 and 1500 <= self.radius <= 10000:
            return 'Terrestrial'
        elif self.mass > 1e25 and self.radius > 30000:
            return 'Gas Giant'
        else:
            return 'Unknown'

    def is_habitable(self):
        """Determine whether the planet is habitable.

        A planet is considered habitable if it is terrestrial.

        Returns:
            bool: True if habitable, False otherwise.

        """
        return self.planet_type() == 'Terrestrial'


    def __str__(self):
        """Return a formatted string representation of the planet.

        Returns:
            str: A string describing the planet and key characteristics.

        """
        return (f"{self.name}: Mass={self.mass:.2e} kg, Radius={self.radius} km, "
                f"Distance={self.distance_from_sun} million km, "
                f"Orbital Speed={self.calculate_orbital_speed()} km/s, "
                f"Surface Gravity={self.calculate_surface_gravity()} m/s^2")

    def calculate_orbital_speed(self):
        """Calculate the orbital speed of the planet.

        Uses the simplified formula: v = 2πr / T.

        Returns:
            float: Orbital speed in km/s (rounded to 2 decimal places).

        """
        # Simplified orbital speed formula: v = 2πr / T
        r_km = self.distance_from_sun * 1e6  # convert million km to km
        T_sec = self.orbital_period * 24 * 3600  # convert days to seconds
        speed = (2 * pi * r_km) / T_sec
        return round(speed, 2)


    def calculate_surface_gravity(self):
        """Calculate the surface gravity of the planet.

        Uses the formula: g = Gm / r².

        Returns:
            float: Surface gravity in m/s² (rounded to 2 decimal places).

        """
        G = 6.67430e-11  # m^3/kg/s^2
        radius_m = self.radius * 1000  # convert km to meters
        gravity = (G * self.mass) / (radius_m ** 2)
        return round(gravity, 2)  # m/s^2
