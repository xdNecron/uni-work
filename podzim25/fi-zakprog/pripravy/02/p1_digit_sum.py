from ib111 import week_02  # noqa


# Implementujte funkci ‹power_digit_sum›, která vrátí „speciální“
# ciferný součet čísla ‹number›, který se od běžného ciferného
# součtu liší tím, že každou cifru před přičtením umocníme na číslo
# její pozice. Pozice číslujeme zleva, přičemž první má číslo 1.
# Vstupem funkce ‹power_digit_sum› bude libovolné nezáporné celé
# číslo, na výstupu se očekává celé číslo. Výpočet budeme provádět
# v číselné soustavě se základem 7.

# Příklad: Číslo ⟦1234⟧ zapíšeme v sedmičkové soustavě jako
# ⟦(3412)₇⟧ – skutečně, ⟦3⋅7³ + 4⋅7² + 1⋅7¹ + 2⋅7⁰ = 1029 + 196 + 7
# + 2 = 1234⟧.  Proto ‹power_digit_sum(1234)› získáme jako ⟦3¹ + 4²
# + 1³ + 2⁴ = 36⟧.

def get_heptal(number):
    result = 0
    exp = 0
    i = number

    while i != 0:
        result += (i % 7) * 10**exp
        i //= 7
        exp += 1

    return result


def get_digit(number, k):
    return (number // 10**k) % 10


def get_digit_count(number):
    i = number
    count = 0

    while i != 0:
        i //= 10
        count += 1

    return count


def power_digit_sum(number):

    total = 0
    n_heptal = get_heptal(number)
    exp = get_digit_count(n_heptal)

    for i in range(1, exp + 1):
        total += get_digit(n_heptal, i - 1)**exp
        exp -= 1

    return total


def main() -> None:
    assert power_digit_sum(7) == 1
    assert power_digit_sum(1234) == 36
    assert power_digit_sum(333) == 95
    assert power_digit_sum(52891) == 46693


if __name__ == "__main__":
    main()
