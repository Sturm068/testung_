"""
Standardabweichung-Rechner (Standard Deviation Calculator)

Berechnet die Standardabweichung einer Liste von Zahlen.
(Calculates the standard deviation of a list of numbers.)

Lizenz: MIT License - siehe LICENSE-Datei
"""

import math


def mittelwert(zahlen):
    """Berechnet den Mittelwert (arithmetic mean) einer Liste von Zahlen."""
    if not zahlen:
        raise ValueError("Die Liste darf nicht leer sein.")
    return sum(zahlen) / len(zahlen)


def standardabweichung(zahlen, population=True):
    """
    Berechnet die Standardabweichung einer Liste von Zahlen.

    Args:
        zahlen: Liste von Zahlen.
        population: True fuer Populationsstandardabweichung (geteilt durch n),
                    False fuer Stichprobenstandardabweichung (geteilt durch n-1).

    Returns:
        Die Standardabweichung als float.

    Raises:
        ValueError: Wenn die Liste leer ist oder bei population=False weniger
                    als 2 Werte enthaelt.
    """
    if not zahlen:
        raise ValueError("Die Liste darf nicht leer sein.")
    n = len(zahlen)
    if not population and n < 2:
        raise ValueError(
            "Fuer die Stichprobenstandardabweichung werden mindestens 2 Werte benoetigt."
        )

    mw = mittelwert(zahlen)
    teiler = n if population else n - 1
    varianz = sum((x - mw) ** 2 for x in zahlen) / teiler
    return math.sqrt(varianz)


def main():
    print("=== Standardabweichung-Rechner ===")
    print("Geben Sie Zahlen ein (durch Leerzeichen getrennt):")
    eingabe = input("> ").strip()

    try:
        zahlen = [float(x) for x in eingabe.split()]
    except ValueError:
        print("Fehler: Bitte nur Zahlen eingeben.")
        return

    if not zahlen:
        print("Fehler: Keine Zahlen eingegeben.")
        return

    print(f"\nEingegebene Zahlen: {zahlen}")
    print(f"Anzahl (n):         {len(zahlen)}")
    print(f"Mittelwert:         {mittelwert(zahlen):.4f}")
    print(f"Standardabweichung (Population, n):   {standardabweichung(zahlen, population=True):.4f}")
    if len(zahlen) >= 2:
        print(f"Standardabweichung (Stichprobe, n-1): {standardabweichung(zahlen, population=False):.4f}")


if __name__ == "__main__":
    main()
