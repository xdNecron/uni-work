from ib111 import week_03  # noqa
from math import isclose, sqrt


# Napište čistou funkci, která dostane na vstup seznam bodů v rovině
# (tj. seznam dvojic čísel) a vrátí délku lomené čáry, která těmito
# body prochází (tzn. takové, která vznikne spojením každých dvou
# sousedních bodů seznamu úsečkou). Souřadnice i délky
# reprezentujeme čísly s plovoucí desetinnou čárkou (typ ‹float›).

# Například seznam ‹[(0, 0), (1, 0), (1, 1), (2, 1)]› definuje tuto
# lomenou čáru:
#
#       (1, 1) ┌───▶(2, 1)
#              │
#    (0, 0)╶───┘(1, 0)
#
# složenou ze tří segmentů (úseček) velikosti 1. Její délka je 3.

def get_distance(a, b):
    a_x, a_y = a
    b_x, b_y = b

    return sqrt((a_x - b_x)**2 + (a_y - b_y)**2)


def length(points):
    pair_count = len(points) - 1
    line = 0.0

    for i in range(0, pair_count):
        a, b = points[i], points[i + 1]
        line += get_distance(a, b)

    return line


def main():
    assert isclose(length([(0.0, 0.0), (1.0, 0.0)]), 1.0)
    assert isclose(length([(3.0, 0.0), (0.0, 4.0)]), 5.0)
    assert isclose(length([(0.0, 1.0), (1.0, 1.0), (1.0, 2.0)]), 2.0)
    assert isclose(length([(0.0, 0.0)]), 0.0)
    assert isclose(length([]), 0.0)
    assert isclose(length([(3.0, 5.0), (3.0, 15.0), (4.0, 15.0),
                           (4.0, 0.0), (0.0, 0.0)]), 30.0)
    assert isclose(length([(0.0, 0.0), (3.0, 4.0)]), 5.0)
    assert isclose(length([(0.0, 0.0), (3.0, 4.0), (3.0, 7.0)]), 8.0)


if __name__ == "__main__":
    main()
