from ib111 import week_10  # noqa


# Napište čistou funkci, která ze vstupního seznamu vytvoří seznam
# všech jeho permutací (tedy seznamů takových, že jsou tvořena
# stejnými hodnotami v libovolném pořadí). Výsledný seznam permutací
# nechť je uspořádán lexikograficky.

# Nápověda: řešení se znatelně zjednoduší, budete-li celou dobu
# pracovat se seřazenou verzí vstupního seznamu (seřazení je nakonec
# také jen permutace). Dobré řešení pak vytvoří každou permutaci
# pouze jednou a také je vytvoří rovnou ve správném pořadí.

def permutations(word: list[int]) -> list[list[int]]:
    func_input = sorted(word)
    return make_permutations(func_input)


def make_permutations(source: list[int]) -> list[list[int]]:
    res: list[list[int]] = [source]
    last = source.copy()

    for i in range(len(last)):
        if i == 0:
            permutate(1, last, res)
        elif i > 0 and last[i] != last[0]:
            last[0], last[i] = last[i], last[0]
            res.append(last.copy())
            permutate(1, last, res)

    return res


def permutate(id: int, source: list[int], res: list[list[int]]) -> bool:
    if id >= len(source) - 1:
        return True

    if source[id] == source[id + 1]:
        return False

    new = source.copy()
    new[id], new[id + 1] = new[id + 1], new[id]
    res.append(new)

    if not permutate(id + 1, new, res):
        res.pop()

    return True


def main() -> None:
    assert permutations([]) == [[]]
    assert permutations([1]) == [[1]]
    assert permutations([1, 1]) == [[1, 1]]
    assert permutations([1, 2]) == [[1, 2], [2, 1]]
    assert permutations([3, 1, 2]) == [[1, 2, 3],
                                       [1, 3, 2],
                                       [2, 1, 3],
                                       [2, 3, 1],
                                       [3, 1, 2],
                                       [3, 2, 1]]


if __name__ == '__main__':
    main()
