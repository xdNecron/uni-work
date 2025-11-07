# from ib111 import week_01  # noqa
from math import sqrt, isqrt
import time


# Napište funkci ‹largest_triple›, která najde pythagorejskou
# trojici ⟦(a, b, c)⟧ – totiž takovou, že ⟦a⟧, ⟦b⟧ a ⟦c⟧ jsou
# přirozená čísla a platí ⟦a² + b² = c²⟧ (tzn. tvoří pravoúhlý
# trojúhelník). Hledáme trojici, která:
#
#  1. má největší možný součet ⟦a + b + c⟧,
#  2. hodnoty ⟦a⟧, ⟦b⟧ jsou menší než ‹max_side›.
#
# Výsledkem funkce bude součet ⟦a + b + c⟧, tedy největší možný
# obvod pravoúhlého trojúhelníku, jsou-li obě jeho odvěsny kratší
# než ‹max_side›. Předpokládejte, že ‹max_side› bude vždy alespoň 5.

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def generate_primitive_triples(limit):
    primitive_triples = set()
    m_limit = int(sqrt(limit)) + 1
    for m in range(2, m_limit):
        for k in range(1, m):
            if gcd(m, k) == 1 and (m - k) % 2 == 1:
                a = m*m - k*k
                b = 2*m*k
                c = m*m + k*k
                if a < limit and b < limit:
                    primitive_triples.add(tuple(sorted((a, b, c))))
    return primitive_triples


def largest_triple(max_side):
    primitives = generate_primitive_triples(max_side)
    max_sum = 0

    for a_p, b_p, c_p in primitives:
        j = 1
        while j * a_p < max_side and j * b_p < max_side:
            current_sum = j * a_p + j * b_p + j * c_p
            max_sum = max(max_sum, current_sum)
            j += 1

    return max_sum


def main():
    assert largest_triple(5) == 12
    assert largest_triple(10) == 24
    assert largest_triple(25) == 72
    assert largest_triple(100) == 288
    assert largest_triple(150) == 490
    assert largest_triple(1000) == 3290


if __name__ == "__main__":
    start = time.time()
    main()
    end = time.time()
    print("time taken:", end - start)
