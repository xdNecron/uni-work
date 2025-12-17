from ib111 import week_12  # noqa
from math import isqrt

# Napište čistou funkci ‹highly_composite›, která dostane na vstupu
# množinu přirozených čísel a vrátí množinu těch z nich, která jsou
# vysoce složená relativně k původní množině. Přirozené číslo je
# vysoce složené, má-li striktně víc dělitelů (a to včetně těch,
# které v zadané množině nejsou), než libovolné menší číslo ze
# zadané množiny.


def is_prime(num: int) -> bool:
    if num <= 1:
        return False
    if num > 2 and num % 2 == 0:
        return False
    if num == 3:
        return True

    for i in range(3, isqrt(num) + 1, 2):
        if num % i == 0:
            return False

    return True


def next_prime(num: int) -> int:
    i = num + 1
    while not is_prime(i):
        i += 1
    return i


def div_count(num: int) -> int:
    res = 1
    prime = 2

    while num > 1:
        count = 0
        while num % prime == 0:
            count += 1
            num //= prime
        prime = next_prime(prime)
        res *= count + 1 if count > 0 else 1

    return res


def highly_composite(numbers: set[int]) -> set[int]:
    composite: set[int] = set()
    s_nums: list[int] = sorted(numbers)
    _max = 0

    for i in s_nums:
        current = div_count(i)
        if current > _max:
            composite.add(i)
            _max = current

    return composite


def main() -> None:
    small_c = {1, 2, 4, 6, 12, 24, 36, 48}

    assert highly_composite({1, 3, 7, 12}) == {1, 3, 12}
    assert highly_composite(set(range(1, 50))) == small_c

    big1 = set(range(1, 100)) | big_set(6, 4)
    big2 = set(range(1, 1000)) | big_set(6, 8)
    big1_c = {60, big_n(4, 2), big_n(5, 2), big_n(4, 3), big_n(5, 3)}
    big2_c = {60, 120, 180, 240, 360, 720, 840,
              big_n(5, 5), big_n(5, 6), big_n(5, 7)}
    assert highly_composite(big1) == small_c | big1_c
    assert highly_composite(big2) == small_c | big2_c


def big_set(a: int, b: int) -> set[int]:
    return set([big_n(i, j)
                for i in range(1, a)
                for j in range(b)])


def big_n(i: int, j: int) -> int:
    num: int = 7 ** i * 10099 ** j
    return num


if __name__ == '__main__':
    main()
