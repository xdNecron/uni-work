from ib111 import week_01  # noqa


# Napište funkci ‹nested›, která spočítá ‹n›-tý člen posloupnosti
# (počítáno od 0), která vznikne napojením postupně se
# prodlužujících prefixů přirozených čísel.
#
# Nechť ⟦Aᵢ⟧ je posloupnost čísel ⟦1⟧ až ⟦i⟧:
#
#  ⟦ A₁ → 1
#    A₂ → 1, 2
#    A₃ → 1, 2, 3
#    A₄ → 1, 2, 3, 4
#    A₅ → 1, 2, 3, 4, 5 ⟧
#
# Hledaná posloupnost ⟦B⟧ vznikne napojením posloupností ⟦A₁⟧, ⟦A₂⟧,
# ⟦A₃⟧ … (do nekonečna) za sebe:
#
#  ⟦ B  → 1, 1, 2, 1, 2, 3, 1, 2, 3, 4, 1, 2, 3, 4, 5, 1, 2, … ⟧
#
# Vaším úkolem je najít ‹n›-tý prvek posloupnosti ⟦B⟧.

def get_subseq_num(n):

    k = 1
    sub_count = 0

    while n - k > 0:
        n -= k
        k += 1
        sub_count += 1

    return sub_count


def get_sequence_item(n):

    k = 1

    while n - k > 0:
        n -= k
        k += 1

    return n


def get_sequence_sum(length):

    if length % 2 == 1:
        return (((length - 1) // 2) * (length + 1)) + ((length + 1) // 2)

    return (length // 2) * (length + 1)


def nested(n):
    return get_sequence_item(n + 1)

# Dále napište funkci ‹nested_sum›, která spočítá sumu prvních ‹n› členů
# této posloupnosti.


def nested_sum(n):

    subseq_sum = 0

    # get number of last whole subseqnece and 'leftover'
    subseq_num = get_subseq_num(n)
    leftover_len = get_sequence_item(n)

    # sum up all whole subsequences
    for i in range(1, subseq_num + 1):
        subseq_sum += get_sequence_sum(i)

    subseq_sum += get_sequence_sum(leftover_len)

    return subseq_sum


def main():
    assert nested(0) == 1
    assert nested(1) == 1
    assert nested(2) == 2
    assert nested(8) == 3
    assert nested(9) == 4
    assert nested(25) == 5
    assert nested(130) == 11

    assert nested_sum(2) == 2
    assert nested_sum(5) == 7
    assert nested_sum(13) == 26
    assert nested_sum(30) == 87
    assert nested_sum(100) == 500


if __name__ == "__main__":
    main()
