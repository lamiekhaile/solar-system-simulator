"""Unit tests for the Star class."""

import unittest

from star import Star


class TestStar(unittest.TestCase):
    """Test cases for the Star class."""

    def test_constructor(self):
        """Test cases for the Star class."""
        s = Star('Apollo', 5.97e10, 'G-type')

        self.assertEqual(s.name,'Apollo')
        self.assertEqual(s.mass, 5.97e10)
        self.assertEqual(s.type, 'G-type')

    def test_string(self):
        """Test that the constructor correctly initializes attributes."""
        s = Star('Apollo', 5.97e10, 'G-type')
        line = s.__str__()
        self.assertIsInstance(line, str)
        self.assertEqual(line, 'Star Apollo: Type=G-type, Mass=5.97e+10 kg')



if __name__ == "__main__":
    unittest.main(verbosity=2)
