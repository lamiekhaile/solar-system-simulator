"""Unit tests for the SolarSystem class."""
import unittest

from solar_system import SolarSystem


class TestSolarSystem(unittest.TestCase):
    """Test cases for the SolarSystem class."""

    def test_constructor(self):
        """Test that the constructor initializes default attributes correctly."""
        s = SolarSystem()

        self.assertEqual(s.name, 'Unknown')
        self.assertEqual(s.star, None)
        self.assertIsInstance(s.planets, list)

    def test_read_planets(self):
        """Test that read_planets returns a non-empty list of Planet objects."""
        s = SolarSystem()
        planets = s.read_planets()

        self.assertIsInstance(planets, list)
        self.assertGreater(len(planets), 0)

        from planet import Planet
        for p in planets:
            self.assertIsInstance(p, Planet)



if __name__ == "__main__":
    unittest.main(verbosity=2)
