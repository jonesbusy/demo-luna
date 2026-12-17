"""Moon phases."""

from datetime import date

SYNODIC_MONTH = 29.530588853
NEW_MOON = date(2000, 1, 6)


def age(day: date) -> float:
    """Days since the last new moon."""
    return (day - NEW_MOON).days % SYNODIC_MONTH


def phase(day: date) -> str:
    """Name of the phase."""
    return "full moon" if 13.8 < age(day) < 15.8 else "new moon"
