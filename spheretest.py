import unittest
import sphere
import math


class sphereTest(unittest.TestCase):
    # Unit tests for sphere.volume()

    def test_volume1(self):
        # radius 1
        expected = (4.0 / 3.0) * math.pi * 1**3
        self.assertAlmostEqual(sphere.volume(1), expected, places=6)

    def test_volume2(self):
        # radius 3
        expected = (4.0 / 3.0) * math.pi * 3**3
        self.assertAlmostEqual(sphere.volume(3), expected, places=6)

    def test_volume3(self):
        # radius 10
        expected = (4.0 / 3.0) * math.pi * 10**3
        self.assertAlmostEqual(sphere.volume(10), expected, places=6)


if __name__ == "__main__":
    unittest.main()
