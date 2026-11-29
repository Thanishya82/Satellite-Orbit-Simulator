import unittest
from orbit_math import orbit_details, alignment_time


class OrbitTests(unittest.TestCase):

    def test_500_km_orbit(self):
        radius, speed, period = orbit_details(500)

        self.assertEqual(radius, 6871)
        self.assertAlmostEqual(speed, 7.62, places=2)
        self.assertAlmostEqual(period / 60, 94.5, delta=0.2)

    def test_higher_orbit_is_slower(self):
        _, speed1, period1 = orbit_details(500)
        _, speed2, period2 = orbit_details(1000)

        self.assertLess(speed2, speed1)
        self.assertGreater(period2, period1)

    def test_alignment_time(self):
        _, _, t1 = orbit_details(500)
        _, _, t2 = orbit_details(1000)

        result = alignment_time(t1, t2)

        self.assertAlmostEqual(
            result / 3600, 15.8, delta=0.2
        )

    def test_same_altitude(self):
        _, _, t1 = orbit_details(500)
        _, _, t2 = orbit_details(500)

        result = alignment_time(t1, t2)

        self.assertIsNone(result)
    

    def test_invalid_altitude(self):
        with self.assertRaises(ValueError):
            orbit_details(-100)

        with self.assertRaises(ValueError):
            orbit_details(0)

    def test_invalid_period(self):
        with self.assertRaises(ValueError):
            alignment_time(0, 500)

    def test_alignment_symmetry(self):
        _, _, t1 = orbit_details(500)
        _, _, t2 = orbit_details(1000)

        self.assertAlmostEqual(
            alignment_time(t1, t2),
            alignment_time(t2, t1)
        )


if __name__ == "__main__":
    unittest.main()