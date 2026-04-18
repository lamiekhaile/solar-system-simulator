"""Star module for the Solar System project.

Defines the Star class, which represents a star with a name, mass, and type.
"""

class Star:
    """Represent a star in a solar system.

    Attributes:
        name (str): Name of the star.
        mass (float): Mass of the star in kilograms.
        type (str): Classification/type of the star.

    """

    def __init__ (self, name, mass, star_type):
        """Initialize a Star object.

        Args:
            name (str): Name of the star.
            mass (float): Mass of the star in kilograms.
            star_type (str): Classification/type of the star.

        """
        self.name = name
        self.mass = mass
        self.type = star_type

    def __str__ (self):
        """Return a formatted string representation of the star.

        Returns:
            str: A string describing the star's name, type, and mass.

        """
        return f'Star {self.name}: Type={self.type}, Mass={self.mass} kg'
