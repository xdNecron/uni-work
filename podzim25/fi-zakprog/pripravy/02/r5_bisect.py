from ib111 import week_02  # noqa
from math import sqrt


# † Napište funkci ‹bisect›, která aproximuje kořen spojité funkce
# ⟦f⟧ (předané parametrem ‹fun›) s chybou menší než ‹epsilon› na
# zadaném intervalu od ‹low› po ‹high› včetně. Algoritmus bisekce
# předpokládá, že v zadaném intervalu se nachází právě jedno řešení.
#
# Při hledání řešení postupujte následovně:
#
#  1. spočtěte hodnotu funkce pro bod uprostřed intervalu, a je-li
#     výsledek v rozsahu povolené chyby, vraťte tento bod,
#  2. jinak spočtěte hodnoty funkce v hraničních bodech intervalu
#     a zjistěte, ve které polovině má funkce kořen,
#  3. opakujte výpočet s vybranou polovinou jako s novým intervalem.
#
# Chybu ⟦e⟧ spočtete v bodě ⟦x⟧ jako ⟦e = |f(x)|⟧.
#
# Poznámka: funkci předanou parametrem můžete v Pythonu normálně
# volat jako libovolnou jinou funkci.

def bisect(fun, low, high, eps):
    root = (low + high) / 2

    e = abs(fun(root))

    while e >= eps:
        min_ = fun(low)
        max_ = fun(high)

        minimal_e = low if abs(min_) <= abs(max_) else high

        low = min(root, minimal_e)
        high = max(root, minimal_e)

        root = (low + high) / 2

        e = abs(fun(root))

    return root


def fun_a(x):
    return x ** 2 - 3


def fun_b(x):
    return x ** 3 - x - 1


def fun_c(x):
    return sqrt(x) / x - x ** 3 + 5


def main():
    bisect(fun_a, 1.0, 2.0, 0.01)
    assert abs(fun_a(bisect(fun_a, 1.0, 2.0, 0.01))) < 0.01
    assert abs(fun_a(bisect(fun_a, 1.0, 2.0, 0.0001))) < 0.0001
    assert abs(fun_b(bisect(fun_b, 1.0, 5.0, 0.001))) < 0.001
    assert abs(fun_c(bisect(fun_c, 1.0, 10.0, 0.001))) < 0.001


if __name__ == "__main__":
    main()
