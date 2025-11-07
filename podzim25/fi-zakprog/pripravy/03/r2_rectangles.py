from ib111 import week_03  # noqa


# Napište (čistou) funkci, která jako parametr dostane seznam
# obdélníků a vrátí seznam obdélníků, které se překrývají s nějakým
# jiným. Obdélník samotný je reprezentovaný dvěma body (levým dolním
# a pravým horním rohem, a má nenulovou výšku i šířku). Obdélníky
# budeme zapisovat jako dvojice dvojic – ‹((0, 0), (1, 2))›
# například reprezentuje tento obdélník:
#
#           ┌───┐(1, 2)
#           │   │
#           │   │
#     (0, 0)└───┘
#
# Mohl by se Vám hodit predikát, který je pravdivý, když se dva
# obdélníky překrývají:

def has_overlap(a, b):
    smaller, larger = min(a, b), max(a, b)
    _, s2 = smaller
    l1, l2 = larger

    s2x, s2y = s2
    l1x, l1y = l1
    l2x, l2y = l2

    is_l1 = l1x > s2x or l1y > s2y
    is_l2 = l2x > s2x or l2y > s2y

    return not (is_l1 and is_l2)


def filter_overlapping(rectangles):

    res = []

    for i, rec in enumerate(rectangles):
        is_added = False

        for j, rec2 in enumerate(rectangles):
            if i != j and has_overlap(rec, rec2) and not is_added:
                res.append(rec)
                is_added = True

    return res


def main():
    r1 = ((1, 1), (2, 2))
    r2 = ((0, 0), (2, 2))
    r3 = ((-2, -2), (-1, -1))
    r4 = ((10, 15), (25, 35))

    # filter_overlapping([r3, r2, r1, r4])
    assert filter_overlapping([]) == []
    assert filter_overlapping([r1]) == []
    assert filter_overlapping([r1, r1]) == [r1, r1]
    assert filter_overlapping([r1, r2]) == [r1, r2]
    assert filter_overlapping([r2, r1]) == [r2, r1]

    assert filter_overlapping([r3, r2, r1, r4]) == [r2, r1]
    assert filter_overlapping([r2, ((1, 10), (10, 20))]) == []
    assert filter_overlapping([((15, 0), (17, 8)),
                               ((1, 10), (10, 20))]) == []
    l2 = [((0, 0), (2, 2)),
          ((1, 1), (10, 10)),
          ((9, 9), (11, 11))]
    assert filter_overlapping(l2) == l2


if __name__ == "__main__":
    main()
