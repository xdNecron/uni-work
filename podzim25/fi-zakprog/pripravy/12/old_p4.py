from ib111 import week_12  # noqa


# Napište čistou funkci ‹restore_sequence›, která dostane neprázdný řetězec
# složený pouze z číslic 0 a 1 a vrátí množinu všech možných
# řetězců, které vzniknou doplněním znaků čárky ‹','› do původního
# řetězce tak, aby části jimi oddělené byly dvojkové zápisy čísel
# v intervalu od ‹low› do ‹high› včetně. Hodnota ‹low› bude vždy
# alespoň 1. Rozdělení musí být takové, že žádný zápis neobsahuje
# levostranné nuly.

def from_bin(num: str) -> int:
    res = 0
    exp = len(num) - 1

    for char in num:
        if char == "1":
            res += 2**exp
        exp -= 1

    return res


def check_low(sequence: list[str], value: int) -> bool:
    for elem in sequence:
        if from_bin(elem) < value:
            return False

    return True


def check_sequence(sequence: list[str], low: int, high: int) -> bool:
    for elem in sequence:
        if not low <= from_bin(elem) <= high:
            return False
    return True


def split(sequence: list[str], i: int) -> list[str]:
    if sequence[0][i] == "0":
        return sequence.copy()

    left, right = "", ""
    for j in range(i):
        left += sequence[0][j]
    for j in range(i, len(sequence[0])):
        right += sequence[0][j]

    return [left, right] + [sequence[j] for j in range(1, len(sequence))]


def restore_sequence(digits: str, low: int, high: int) -> set[str]:
    res: set[str] = set()
    restore_rec([digits], low, high, len(digits) - 1, res)
    return res


def restore_rec(sequence: list[str], low: int, high: int,
                rem: int, res: set[str]) -> None:
    if check_sequence(sequence, low, high):
        res.add(",".join(sequence))

    if rem == 0:
        return

    for i in range(rem, 0, -1):
        new = split(sequence, i)
        if check_low(new, low):
            restore_rec(new, low, high, i - 1, res)


def main() -> None:
    assert restore_sequence("1111", 2, 3) == {"11,11"}
    assert restore_sequence("11110", 1, 6) == \
        {"1,1,1,10", "11,1,10", "11,110", "1,1,110", "1,11,10"}
    assert restore_sequence("1111", 100, 200) == set()
    assert restore_sequence("101010", 2, 10) \
        == {"10,10,10", "10,1010", "1010,10"}
    assert restore_sequence("1001", 1, 30) == {"1001", "100,1"}
    assert restore_sequence("111101111", 0b101, 0b111) == {"111,101,111"}
    assert restore_sequence("1110101", 1, 9) == {
        "1,1,10,101",
        "11,10,101",
        "11,10,10,1",
        "1,110,101",
        "1,110,10,1",
        "1,1,10,10,1",
    }
    restore_sequence("111100100", 3, 1)


if __name__ == '__main__':
    main()
