# testung_

Ein einfacher **Standardabweichung-Rechner** (Standard Deviation Calculator) in Python.

## Verwendung (Usage)

```bash
python standardabweichung.py
```

Geben Sie die gewünschten Zahlen (durch Leerzeichen getrennt) ein, z. B.:

```
=== Standardabweichung-Rechner ===
Geben Sie Zahlen ein (durch Leerzeichen getrennt):
> 2 4 4 4 5 5 7 9

Eingegebene Zahlen: [2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]
Anzahl (n):         8
Mittelwert:         5.0000
Standardabweichung (Population, n):   2.0000
Standardabweichung (Stichprobe, n-1): 2.1381
```

## Funktionen

| Funktion | Beschreibung |
|---|---|
| `mittelwert(zahlen)` | Berechnet den Mittelwert der Zahlen |
| `standardabweichung(zahlen, population=True)` | Berechnet die Standardabweichung (Population oder Stichprobe) |

## Tests

```bash
python -m pytest test_standardabweichung.py -v
```

## Lizenz (License)

[MIT License](LICENSE) – frei verwendbar, keine Haftung.
