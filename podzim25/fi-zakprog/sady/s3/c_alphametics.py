from ib111 import week_10  # noqa


# «Slovní aritmetika¹» (někdy též cryptarithm nebo algebrogram) je matematický
# hlavolam zadaný jako rovnice se slovy, např. „SEND + MORE = MONEY“.
# Cílem je přiřadit každému písmenu unikátní² číslici tak, aby po jejich
# nahrazení rovnost platila. Přitom zápis žádného z čísel nesmí začínat nulou.
# V tomto konkrétním případě (a v desítkové soustavě) je jediné možné
# řešení, a to S → 9, E → 5, N → 6, D → 7, M → 1, O → 0, R → 8, Y → 2.
# Po tomto nahrazení číslicemi skutečně platí ⟦9567 + 1085 = 10652⟧.
#
# ¹ ‹https://en.wikipedia.org/wiki/Verbal_arithmetic›
# ² „Unikátní“ znamená, že dvě různá písmena nemohou mít přiřazenu stejnou
#   číslici.
#
# Cílem této úlohy je napsat čistou funkci, která podobné hlavolamy řeší,
# a to v zadané poziční soustavě (základem bude vždy celé číslo mezi 2 a 26
# včetně). Omezíme se přitom pouze na sčítání, jiné aritmetické operace
# neuvažujeme. Rovnice na vstupu je zadána dvěma parametry. Levá strana rovnice
# ‹lhs› je seznam (alespoň dvou) slov, přičemž každé slovo je dáno jako seznam
# písmen (jednoznakových řetězců). Pravá strana rovnice je pak je vždy právě
# jedno slovo (seznam písmen).
#
# Funkce vrátí slovník, který každému písmenu hlavolamu přiřazuje unikátní
# hodnotu číslice. Pokud existuje více řešení, funkce vrátí libovolné
# z nich. Pokud neexistuje žádné řešení, funkce vrátí ‹None›.
#
# Nápověda: Použijte techniku backtrackingu. Vzpomeňte si na svá
# základoškolská léta – zejména na sčítání pod sebou, které začíná vždy
# zprava. I zde se k řešení hodí postupně zkoušet přiřazovat hodnoty
# číslicím, které jsou u jednotlivých sčítanců co nejvíce vpravo, a rekurzi
# včas ukončit, když už je jasné, že výsledku není možno dosáhnout.

Word = list[str]
Map = dict[str, int]


def solve(lhs: list[list[str]], rhs: list[str], base: int) \
        -> dict[str, int] | None:
    res: Map = {}
    unassigned: set[str] = set()

    for word in lhs:
        for i in word:
            unassigned.add(i)
    for i in rhs:
        unassigned.add(i)

    first = get_column_missing(lhs, rhs, -1, res)
    if solve_rec(lhs, rhs, -1, 0, base, res, set(), first, len(unassigned)):
        return res

    return None


def solve_rec(lhs: list[Word], rhs: Word,
              index: int, carry: int,
              base: int, _map: Map,
              used: set[int], col: set[str],
              to_assign: int) -> bool:
    if to_assign == 0 and index == -len(rhs):
        is_ok, _ = check_column(lhs, rhs, carry, base, index, _map)
        return is_ok

    if len(col) == 0:
        is_ok, carry_out = check_column(lhs, rhs, carry, base, index, _map)
        if is_ok:
            new_column = get_column_missing(lhs, rhs, index - 1, _map)
            return solve_rec(lhs, rhs, index - 1, carry_out, base, _map,
                             used, new_column, to_assign)
        else:
            return False

    # get missing letters in current column
    for elem in col:
        break
    new = col.copy()
    new.remove(elem)

    # try assignment
    for i in range(base):
        if i in used:
            continue

        _map[elem] = i
        used.add(i)

        if not check_leading(lhs + [rhs], _map, elem):
            _map.pop(elem)
            used.remove(i)
            continue

        if not solve_rec(lhs, rhs, index, carry, base, _map, used,
                         new, to_assign - 1):
            _map.pop(elem)
            used.remove(i)
        else:
            return True

    return False


def check_leading(words: list[Word], _map: Map, letter: str) -> bool:
    for word in words:
        if word[0] == letter and _map[letter] == 0:
            return False

    return True


def get_column_missing(lhs: list[Word], rhs: Word,
                       index: int, _map: Map) -> set[str]:
    res: set[str] = set()
    for word in lhs:
        if index >= -len(word) and word[index] not in _map:
            res.add(word[index])

    if rhs[index] not in _map:
        res.add(rhs[index])

    return res


def check_column(lhs: list[Word], rhs: Word, carry_in: int, base: int,
                 index: int, _map: Map) -> tuple[bool, int]:
    _sum = carry_in

    for word in lhs:
        if index >= -len(word):
            _sum += _map[word[index]]

    if index == -len(rhs):
        return _sum == _map[rhs[index]] and _sum // base == 0, _sum // base

    if _sum % base == _map[rhs[index]]:
        return True, _sum // base

    return False, 0


def main() -> None:
    # SEND + MORE = MONEY
    assert solve([['S', 'E', 'N', 'D'],
                  ['M', 'O', 'R', 'E']],
                 ['M', 'O', 'N', 'E', 'Y'], 10) \
        == {'S': 9, 'E': 5, 'N': 6, 'D': 7, 'M': 1, 'O': 0, 'R': 8, 'Y': 2}

    for base in range(2, 27):
        # XY + XY = YX
        result = solve([['X', 'Y'], ['X', 'Y']], ['Y', 'X'], base)
        if base == 2 or base % 3 != 2:
            assert result is None
        else:
            x = base // 3
            y = 2 * x + 1
            assert result == {'X': x, 'Y': y}


if __name__ == '__main__':
    main()
