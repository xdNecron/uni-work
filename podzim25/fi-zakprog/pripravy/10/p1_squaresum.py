from ib111 import week_10  # noqa
from math import isqrt


# Napište predikát, který rozhodne, zda lze dané číslo ‹num› napsat
# jako součet ⟦∑ᵢ₌₁ⁿaᵢ²⟧, kde ⟦n⟧ je zadáno parametrem ‹count› a
# ⟦aᵢ⟧ jsou po dvou různá kladná čísla. Jinými slovy, lze ‹num›
# zapsat jako součet ‹count› druhých mocnin různých kladných čísel?

def is_sum_of_squares(num: int, count: int) -> bool:
    return check_sum(1, num, count)


def check_sum(start: int, num: int, count: int) -> bool:
    if num == 0 and count == 0:
        return True

    if num < 0 or count <= 0:
        return False

    for n in range(start, isqrt(num) + 1):
        if check_sum(n + 1, num - n**2, count - 1):
            return True

    return False


def main() -> None:
    assert is_sum_of_squares(42, 3)
    assert not is_sum_of_squares(42, 2)
    assert not is_sum_of_squares(18, 2)
    assert not is_sum_of_squares(100, 3)
    assert is_sum_of_squares(100, 5)
    assert not is_sum_of_squares(1000, 13)


if __name__ == '__main__':
    main()
