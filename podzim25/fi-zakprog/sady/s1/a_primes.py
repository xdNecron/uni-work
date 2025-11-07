from ib111 import week_01  # noqa
import math


# Napište čistou funkci ‹nth_smallest_prime_divisor›, která vrátí ‹index›-té
# nejmenší prvočíslo vyskytující se v prvočíselném rozkladu čísla ‹num›.
# Pokud se v rozkladu vyskytuje některé prvočíslo vícekrát, počítáme všechny
# jeho výskyty, tedy např. v čísle ⟦2 · 2 · 3 · 3 · 3 · 5 = 540⟧ je třetím
# nejmenším prvočíslem číslo 3. Pokud má ‹num› méně než ‹index› prvočísel
# v rozkladu, funkce vrátí ‹None›.
#
# Předpokládejte, že ‹num› i ‹index› jsou kladná celá čísla.
# Zde indexujeme od 1, tedy první prvočíslo v rozkladu má ‹index› 1.
#
# Je potřeba, aby vaše funkce fungovala rozumně rychle i pro velmi velká
# čísla, u nichž je hledané prvočíslo malé. (Není třeba vymýšlet zvláště
# chytrá řešení, jen je třeba nedělat zbytečnou práci navíc.)

def is_prime(n):

    if n == 1:
        return False
    if n % 2 == 0 and n != 2:
        return False

    for i in range(3, math.isqrt(n) + 1, 2):
        if n % i == 0:
            return False

    return True


def find_next_prime(n):

    if n < 2:
        return 2

    n += 1 if n % 2 == 0 else 2

    while not is_prime(n):
        n += 2

    return n


def nth_smallest_prime_divisor(num, index):
    if num == 1:
        return None

    div = 2
    count = 0

    while not is_prime(num):

        while num % div != 0:
            div = find_next_prime(div)

        num //= div
        count += 1

        if count == index:
            return div

    return num if index - 1 == count else None


def main():
    assert nth_smallest_prime_divisor(20, 1) == 2
    assert nth_smallest_prime_divisor(42350, 2) == 5
    assert nth_smallest_prime_divisor(42350, 3) == 5
    assert nth_smallest_prime_divisor(42350, 4) == 7
    assert nth_smallest_prime_divisor(42350, 7) is None
    assert nth_smallest_prime_divisor(1, 1) is None


if __name__ == '__main__':
    main()
