"""Unit tests for the Planet class."""

import unittest

from planet import Planet


class TestPlanet(unittest.TestCase):
    """Test cases for the Planet class."""

    def test_constructor(self):
        """Test that the constructor initializes attributes correctly."""
        p = Planet("Earth", 5.97e24, 6371, 149.6, 365)

        self.assertEqual(p.name,'Earth')
        self.assertEqual(p.mass, 5.97e24)
        self.assertEqual(p.radius, 6371)
        self.assertEqual(p.distance_from_sun, 149.6)
        self.assertEqual(p.orbital_period, 365)

    def test_planet_type_terrestrial(self):
        """Test that terrestrial planets are classified correctly."""
        p = Planet("Earth", 5.97e24, 6371, 149.6, 365)
        self.assertEqual(p.planet_type(), 'Terrestrial')

    def test_planet_type_gas_giant(self):
        """Test that gas giants are classified correctly."""
        p = Planet("Jupiter", 2e25, 40000, 100, 1000)
        self.assertEqual(p.planet_type(), 'Gas Giant')


    def test_planet_type_other(self):
        """Test that planets not matching criteria are labeled 'Unknown'."""
        p = Planet("Unknown", 1e24, 40000, 100, 1000)
        self.assertEqual(p.planet_type(), 'Unknown')

    def test_is_habitable(self):
        """Test that terrestrial planets are considered habitable."""
        p = Planet("Earth", 5.97e24, 6371, 149.6, 365)
        self.assertTrue(p.is_habitable())

    def test_is_not_habitable(self):
        """Test that non-terrestrial planets are not habitable."""
        p = Planet("Unknown", 1e24, 40000, 100, 1000)
        self.assertFalse(p.is_habitable())

    def test_get_info(self):
        """Test that get_info returns correct dictionary structure and values."""
        p = Planet("Earth", 5.97e24, 6371, 149.6, 365)
        info = p.get_info()
        self.assertIsInstance(info, dict)
        self.assertEqual(info['mass'], 5.97e24)
        self.assertEqual(info['name'], 'Earth')
        self.assertEqual(info['distance_from_sun'], 149.6)
        self.assertEqual(info['orbital_period'], 365)
        self.assertIn("orbital_speed", info)
        self.assertIn("surface_gravity", info)



if __name__ == "__main__":
    unittest.main(verbosity=2)













