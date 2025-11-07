from ib111 import week_05  # noqa


# V tomto příkladu dostanete dva seznamy obsahující celá čísla.
# Vaším úkolem je napsat čistou funkci ‹largest_common_sublist_sum›,
# která najde takový společný podseznam seznamů ‹left› a ‹right›,
# který má největší celkový součet, a tento součet vrátí.

# Podseznamem seznamu ‹S› myslíme takový seznam ‹T›, pro který
# existuje číslo ‹k› takové, že platí ‹S[k + i] == T[i]› pro všechna
# ‹i› taková, že ⟦0 ≤ i < len(T)⟧. Například seznam ‹[1, 2]› je
# podseznamem seznamu ‹[0, 1, 2, 3]›, kde ‹k = 1›.

# Složitost smí být v nejhorším případě až kubická vzhledem k délce
# delšího vstupního seznamu.

SumDict = dict[int, list[list[int]]]


def get_sublists(source: list[int], length: int) -> list[list[int]]:

    assert len(source) >= length, \
        "length must be shorter than or equal to len(source)"

    sublists: list[list[int]] = []

    for i in range(len(source) - length + 1):
        sublist: list[int] = []

        for j in range(i, i + length):
            sublist.append(source[j])

        sublists.append(sublist)

    return sublists


def put_list_to_sum(target: list[int],
                    sums: SumDict) -> None:

    sub_sum = sum(target)
    sum_list = sums.get(sub_sum, [])

    sum_list.append(target)
    sums[sub_sum] = sum_list


def process_list(source: list[int],
                 sums: SumDict) -> None:

    for i in range(1, len(source) + 1):
        for s in get_sublists(source, i):
            put_list_to_sum(s, sums)


def find_common_keys(dict1: SumDict, dict2: SumDict) -> list[int]:

    common: list[int] = []

    for k1 in dict1.keys():
        for k2 in dict2.keys():
            if k1 == k2:
                common.append(k2)

    return common


def find_max_common_sublist(dict1: SumDict, dict2: SumDict,
                            common: list[int]) -> int:

    max_key: int = 0

    for key in common:
        val_1 = dict1[key]
        val_2 = dict2[key]

        for i in val_1:
            for j in val_2:
                if i == j:
                    max_key = max(max_key, key)

    return max_key


def largest_common_sublist_sum(left: list[int], right: list[int]) -> int:

    if left == [] or right == []:
        return 0

    left_sums: SumDict = {}
    right_sums: SumDict = {}

    process_list(left, left_sums)
    process_list(right, right_sums)

    common_sums: list[int] = find_common_keys(left_sums, right_sums)

    return find_max_common_sublist(left_sums, right_sums, common_sums)


def main() -> None:
    l1: list[int] = []
    l2 = [1, 2, 3, 4, 5]
    l3 = [2, 3, 4, 6, 7, 9, 10]
    l4 = [1, 2, 3, 8, 9]

    assert largest_common_sublist_sum(l1, l2) == 0
    assert largest_common_sublist_sum(l2, l3) == 9
    assert largest_common_sublist_sum(l2, l4) == 6
    assert largest_common_sublist_sum(l3, l4) == 9


if __name__ == "__main__":
    main()
