"""
Tests fuer den Standardabweichung-Rechner.
"""

import math
import pytest
from standardabweichung import mittelwert, standardabweichung


def test_mittelwert_einfach():
    assert mittelwert([2, 4, 6]) == 4.0


def test_mittelwert_einzelwert():
    assert mittelwert([5]) == 5.0


def test_mittelwert_leer():
    with pytest.raises(ValueError):
        mittelwert([])


def test_standardabweichung_population():
    # Beispiel: [2, 4, 4, 4, 5, 5, 7, 9] -> sigma = 2.0
    zahlen = [2, 4, 4, 4, 5, 5, 7, 9]
    assert math.isclose(standardabweichung(zahlen, population=True), 2.0, rel_tol=1e-9)


def test_standardabweichung_stichprobe():
    zahlen = [2, 4, 4, 4, 5, 5, 7, 9]
    erwartet = math.sqrt(sum((x - 5) ** 2 for x in zahlen) / (len(zahlen) - 1))
    assert math.isclose(standardabweichung(zahlen, population=False), erwartet, rel_tol=1e-9)


def test_standardabweichung_gleiche_werte():
    # Standardabweichung von gleichen Werten ist 0
    assert standardabweichung([3, 3, 3, 3], population=True) == 0.0


def test_standardabweichung_einzelwert():
    # Population-Standardabweichung eines einzelnen Werts ist 0
    assert standardabweichung([7], population=True) == 0.0


def test_standardabweichung_stichprobe_zu_wenig_werte():
    with pytest.raises(ValueError):
        standardabweichung([5], population=False)


def test_standardabweichung_leer():
    with pytest.raises(ValueError):
        standardabweichung([], population=True)
