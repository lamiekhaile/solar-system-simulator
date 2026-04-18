"""Solar system module for the Solar System project.

Defines the SolarSystem class, which loads planet data from a CSV file
and provides methods to manage and display planets.
"""
from planet import Planet
from read_data import ReadPlanets


class SolarSystem:
    """Represent a solar system with a central star and a list of planets.

    Attributes:
        name (str): Name of the solar system.
        star: Central star object (or None if not provided).
        planets (list[Planet]): List of Planet objects in the solar system.

    """

    def __init__(self, name='Unknown', star=[]):
        """Initialize a SolarSystem object.

        Args:
            name (str): Name of the solar system. Defaults to "Unknown".
            star: Central star object. Defaults to None.

        Side Effects:
            Loads planet data from the CSV file and initializes the planets list.

        """
        self.name = name
        self.star = star
        self.planets = self.read_planets()

    def read_planets(self):
        """Read planet data from the CSV file and create Planet objects.

        Returns:
            list[Planet]: A list of Planet objects created from CSV data.

        """
        reader = ReadPlanets()
        planets_dict = reader.read()

        planets = []
        for name, attrs in planets_dict.items():
            mass = float(attrs['mass'])
            radius = float(attrs['radius'])
            distance = float(attrs["distance to sun"])
            orbital_period = float(attrs['orbital period'])

            planets.append(Planet(name, mass, radius, distance, orbital_period))

        return planets

    def add_planet(self, planet):
        """Add a planet to the solar system if its name is not already present.

        Comparison is case-insensitive.

        Args:
            planet (Planet): The Planet object to add.

        Returns:
            bool: True if the planet was added, False if a planet with the same
                  name already exists.

        """
        new_name = planet.name.strip().lower()

        for p in self.planets:
            if p.name.strip().lower() == new_name:
                return False  # already exists, do NOT add

        self.planets.append(planet)
        return True

    def __str__(self):
        """Return a formatted string representation of the solar system.

        Returns:
            str: A formatted description including star and planet information.

        """
        result = f'{self.name}:\n  {self.star}\n'
        for planet in self.planets:
            result += (
                f"  {planet.name}: Mass={planet.mass:.2e} kg, "
                f"Radius={planet.radius} km, "
                f"Distance={planet.distance_from_sun} million km, "
                f"Orbital Speed={planet.calculate_orbital_speed()} km/s "
                f"Surface Gravity={planet.calculate_surface_gravity()} m/s^2\n\n"
            )
        return result

    def find_habitable_planets(self):
        """Return a list of habitable planets in the solar system.

        A planet is considered habitable if its is_habitable() method returns True.

        Returns:
            list[Planet]: List of habitable Planet objects.

        """
        return [planet for planet in self.planets if planet.is_habitable()]


if __name__ == "__main__":
    s = SolarSystem("Milky Way")
