from ib111 import week_06  # noqa

# Uvažujme jednoduché aritmetické výrazy se sčítáním a násobením.
# Budeme je ukládat do dvojice slovníků (‹expr› a ‹const›), a to
# následovně:
#
#  • klíč je vždy jméno proměnné (řetězec),
#  • hodnota ve slovníku ‹expr› je trojice:
#    ◦ první složka je operátor ‹'*'› nebo ‹'+'›,
#    ◦ druhá a třetí složka jsou operandy – názvy proměnných,
#  • hodnota ve slovníku ‹const› je číslo.
#
# Každá proměnná se objeví v nejvýše jednom slovníku. Proměnné,
# které se nenachází v žádném z nich jsou rovny nule.

# Napište čistou funkci, která dostane jako parametry slovníky
# ‹expr› a ‹const› a název proměnné. Výsledkem bude hodnota této
# proměnné. Při vyhodnocování se Vám bude hodit zásobník a pomocný
# slovník.


def evaluate(expr: dict[str, tuple[str, str, str]],
             const: dict[str, int], var: str) -> int:

    stack: list[str] = [var]
    results: dict[str, int] = {}

    while len(stack) > 0:
        exp = stack[-1]

        if exp in results:
            if exp == var:
                return results[exp]

            stack.pop()

        if exp in const and exp == var:
            return const[exp]

        op, a, b = expr[exp]
        vals = []

        for i in [a, b]:
            if i in expr and i not in results:
                stack.append(i)
            elif i in results:
                vals.append(results[i])
            elif i in const:
                vals.append(const[i])

        if len(vals) == 2:
            results[exp] = vals[0] * vals[1] if op == "*" \
                else vals[0] + vals[1]

    return results[var]


def main() -> None:
    assert evaluate({}, {'a': 1}, 'a') == 1
    assert evaluate({'x': ('+', 'a', 'a')}, {'a': 1}, 'x') == 2
    assert evaluate({'x': ('+', 'a', 'b')},
                    {'a': 1, 'b': 2}, 'x') == 3
    assert evaluate({'x': ('+', 'a', 'b'), 'y': ('*', 'x', 'x')},
                    {'a': 1, 'b': 2}, 'x') == 3
    assert evaluate({'x': ('+', 'a', 'b'), 'y': ('*', 'x', 'x')},
                    {'a': 1, 'b': 2}, 'y') == 9


if __name__ == "__main__":
    main()
