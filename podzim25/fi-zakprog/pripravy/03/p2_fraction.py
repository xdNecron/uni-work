from ib111 import week_03  # noqa


# Stejně jako v ‹02/fraction.py› budete v této úloze pracovat s řetězovým
# zlomkem. Tentokrát implementujeme převod opačným směrem, na vstupu bude
# seznam koeficientů řetězového zlomku, a výstupem bude zlomek klasický.
#
# Naprogramujte tedy čistou funkci ‹continued_fraction›, která dostane jako
# parametr seznam koeficientů a vrátí zlomek ve tvaru ‹(numerator,
# denominator)›.

def continued_fraction(coefficients):
    c = coefficients

    res = [1]
    rem = 0

    i = len(c) - 1

    while i >= 0:
        tmp = res[-1] * c[i] + rem
        rem = res[-1]
        res.append(tmp)

        i -= 1

    return res[-1], res[-2]


def main():
    assert continued_fraction([4, 2, 6, 7]) == (415, 93)
    assert continued_fraction([3, 4, 12, 4]) == (649, 200)
    assert continued_fraction([0, 2, 4]) == (4, 9)


if __name__ == "__main__":
    main()
