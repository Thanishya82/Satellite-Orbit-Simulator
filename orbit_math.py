import numpy as np

EARTH_RADIUS = 6371
MU = 398600


def orbit_details(altitude):
    if not np.isfinite(altitude) or altitude <= 0:
        raise ValueError("Altitude must be positive and finite")

    radius = EARTH_RADIUS + altitude
    speed = np.sqrt(MU / radius)
    period = 2 * np.pi * np.sqrt(radius**3 / MU)

    return radius, speed, period


def alignment_time(t1, t2):
    if not np.isfinite(t1) or not np.isfinite(t2):
        raise ValueError("Periods must be finite")

    if t1 <= 0 or t2 <= 0:
        raise ValueError("Periods must be positive")

    if np.isclose(t1, t2, rtol=1e-10, atol=0):
        return None

    return (t1 * t2) / abs(t2 - t1)