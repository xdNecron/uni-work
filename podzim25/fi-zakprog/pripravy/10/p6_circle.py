from ib111 import week_10  # noqa


# Napište (čistou) funkci, která dostane na vstupu množinu čísel a
# vrátí délku nejdelšího šestnáctkového kruhu, který se z nich dá
# vytvořit. Pokud se žádný kruh vytvořit nedá, vrátí 0.

# Šestnáctkový kruh je posloupnost čísel (bez opakování) taková, že
# každé další číslo začíná v šestnáctkovém zápisu stejnou cifrou,
# jakou končí číslo předchozí. Navíc první číslo v posloupnosti
# začíná stejnou číslicí, jakou končí poslední číslo.

def hex_circle(numbers: set[int]) -> int:
    results: list[int] = [0, 0]  # current lenght, max found
    try_hex_circles(numbers.copy(), -1, -1, results)
    return results[1]


def try_hex_circles(numbers: set[int], circle_head: int,
                    tail: int, results: list[int]) -> bool:
    if len(numbers) == 0:
        if circle_head == tail:
            results[1] = results[0]
            return True
        return False

    old_length = results[0]

    for num in numbers:
        num_head, num_tail = get_hex_head(num), num % 16
        new_head = num_head if circle_head < 0 else circle_head

        numbers.remove(num)

        if circle_head < 0 or num_head == tail:
            results[0] += 1
            if not try_hex_circles(numbers, new_head, num_tail, results):
                results[0] -= 1
            else:
                return True

        if circle_head == num_tail:
            results[1] = max(results)

        numbers.add(num)

    results[0] = old_length
    return False


def get_hex_head(n: int) -> int:
    while n > 15:
        n //= 16
    return n


def main() -> None:
    assert hex_circle(set()) == 0
    assert hex_circle({0xabc, 0x123}) == 0
    assert hex_circle({0xabcd, 0xdef, 0xfa}) == 3
    assert hex_circle({0xaba}) == 1
    assert hex_circle({0xabc, 0xca, 0xcd, 0xda}) == 3

    hexes = {0xabc, 0xca, 0xacd, 0xda}
    assert hex_circle(hexes) == 4
    assert hexes == {0xabc, 0xca, 0xacd, 0xda}


if __name__ == '__main__':
    main()
