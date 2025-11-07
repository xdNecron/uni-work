from ib111 import week_06  # noqa


# † Uvažme městskou hromadnou dopravu, která má pojmenované zastávky,
# mezi kterými jezdí (pro nás anonymní) spoje. Spoje mají daný směr:
# není zaručeno, že jede-li spoj z ⟦A⟧ do ⟦B⟧, jede i spoj z ⟦B⟧ do
# ⟦A⟧. Dopravní síť budeme reprezentovat slovníkem, kde klíčem je
# nějaká zastávka ⟦A⟧, a jemu příslušnou hodnotou je seznam
# zastávek, do kterých se lze z ⟦A⟧ dopravit bez dalšího zastavení.

# Napište predikát, který rozhodne, je-li možné dostat se
# z libovolné zastávky na libovolnou jinou zastávku pouze použitím
# spojů ze zadaného slovníku.

def all_connected(stops: dict[str, list[str]]) -> bool:

    for node in stops.keys():
        stack: list[str] = stops[node].copy()
        reachable: set[str] = set(stops[node])
        reachable.add(node)
        travelled_from: set[str] = {node}

        while len(stack) > 0:
            current: str = stack.pop()

            if stops[current] == []:
                return False

            for i in stops[current]:
                if i not in travelled_from:
                    stack.append(i)

            reachable.update(stops[current])
            travelled_from.add(current)

        if reachable != stops.keys():
            return False

    return True
    

def main() -> None:
    assert all_connected({"A": []})
    assert all_connected({"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B"]})
    assert all_connected({"A": ["B"], "B": ["C"], "C": ["D"], "D": ["A"]})
    assert all_connected({"A": ["B", "C", "D"], "B": ["C"], "C": ["A", "B"],
                          "D": ["C"]})

    assert not all_connected({"A": ["B"], "B": []})
    assert not all_connected({"A": ["B", "C"], "B": ["C"], "C": ["B"]})
    assert not all_connected({"A": ["B", "C"], "B": ["C"], "C": ["B"]})
    assert not all_connected({"A": ["B", "C", "D"], "B": ["C"], "C": ["B"],
                              "D": ["A"]})


if __name__ == '__main__':
    main()
