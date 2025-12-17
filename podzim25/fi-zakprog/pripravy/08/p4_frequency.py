from ib111 import week_08  # noqa


# Implementujte čistou funkci ‹frequency_sort›, která podle
# frekvencí výskytu seřadí hodnoty v seznamu ‹values›. Hodnoty se
# stejnou frekvencí výskytu nechť jsou seřazeny vzestupně podle
# hodnoty samotné. Výsledný seznam bude obsahovat každou hodnotu
# právě jednou.

def frequency_sort(values: list[int]) -> list[int]:
    freqs: dict[int, int] = {}

    for i in values:
        freqs[i] = freqs.get(i, 0) + 1

    s_freqs = sorted(freqs.items())

    for i in range(1, len(s_freqs)):
        c_key, c_val = s_freqs[i]
        _, prev = s_freqs[i - 1]
        j = i

        while j > 0 and prev < c_val:
            s_freqs[j] = s_freqs[j - 1]
            j -= 1
            _, prev = s_freqs[j - 1]

        s_freqs[j] = (c_key, c_val)

    return [a for a, _ in s_freqs]


def main() -> None:
    assert frequency_sort([]) == []
    assert frequency_sort([1]) == [1]
    assert frequency_sort([1, 3, 2, 4]) == [1, 2, 3, 4]
    assert frequency_sort([5, 6, 2, 5, 3, 3, 6, 5, 5, 6, 5]) == [5, 6, 3, 2]
    assert frequency_sort([1, 1, 2, 2, 2, 3, 3, 3, 3, 3, 5, 5,
                           5, 4, 4, 4, 4, 4, 4]) == [4, 3, 2, 5, 1]
    records = [1, 2, 2, 2, 3, 3]
    assert frequency_sort(records) == [2, 3, 1]
    assert records == [1, 2, 2, 2, 3, 3]


if __name__ == "__main__":
    main()
