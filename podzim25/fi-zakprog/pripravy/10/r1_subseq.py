from ib111 import week_10  # noqa

# Na vstupu dostanete neprázdný seznam čísel. Vaším úkolem je vrátit
# množinu všech seznamů, které:
#
#  1. jsou vlastními podposloupnostmi vstupního seznamu, tzn.
#     vzniknou ze vstupního seznamu vynecháním alespoň jednoho
#     prvku,
#  2. jsou neklesající, tzn. pro seznam ‹out› a celá čísla ‹i›, ‹j›
#     platí ‹i < j› → ‹out[i] ≤ out[j]›.
#
# Protože datový typ ‹set› neumožňuje ukládat seznamy jako prvky,
# výstup uložte do seznamu (na pořadí jednotlivých posloupností
# v tomto seznamu nezáleží).


def subseq(seq: list[int]) -> list[list[int]]:
    res: list[list[int]] = []
    subseq_rec(seq, 0, [], res)
    return res


def subseq_rec(seq: list[int], index: int, subs: list[int],
               res: list[list[int]]) -> bool:
    if len(subs) > 1 and subs[-2] > subs[-1]:
        return False

    if len(subs) == len(seq) - 1:
        res.append(subs.copy())
        return True

    res.append(subs.copy())

    for i in range(index, len(seq)):
        subs.append(seq[i])

        if not subseq_rec(seq, index + 1, subs, res):
            res.pop()

        subs.pop()

    return True


def main() -> None:
    subseq_test([1], [[]])
    subseq_test([1, 2], [[], [1], [2]])
    subseq_test([2, 1], [[], [1], [2]])
    subseq_test([2, 2, 2], [[], [2], [2, 2]])
    subseq_test([2, 1, 2], [[], [1], [2], [2, 2], [1, 2]])
    subseq_test([-1, 0, 1], [[], [-1], [0], [1],
                             [-1, 0], [-1, 1], [0, 1]])
    subseq_test([1, -12, 0, 55], [[], [1], [-12],
                                  [0], [55], [1, 55],
                                  [-12, 0], [-12, 0, 55],
                                  [-12, 55], [0, 55]])
    subseq_test([3, 2, 1], [[], [3], [2], [1]])


def subseq_test(input_seq: list[int],
                expected: list[list[int]]) -> None:
    original_seq = input_seq.copy()
    result = subseq(input_seq)

    assert input_seq == original_seq

    result.sort()
    expected.sort()
    assert result == expected, (result, expected)


if __name__ == '__main__':
    main()
