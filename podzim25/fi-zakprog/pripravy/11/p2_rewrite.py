from ib111 import week_11  # noqa


# Napište predikát, jehož hodnota bude ‹True› pokud lze požadované slovo
# ‹wanted› utvořit z iniciálního slova ‹initial› pomocí přepisovacích pravidel
# ‹rules› a ‹False› jinak. Slova vytváříme tak, že kterékoli písmeno z již
# vytvořených slov nacházející se mezi klíči slovníku pravidel ‹rules›
# můžeme nahradit za kterékoli písmeno z příslušné hodnoty. (Pro zjednodušení
# možnost zacyklení procesu vytváření slov nemusíte vůbec řešit.)

def is_creatable(wanted: str, initial: str,
                 rules: dict[str, list[str]]) -> bool:
    if len(wanted) != len(initial):
        return False

    if initial == wanted:
        return True

    stack: list[str] = [initial]
    checked: set[str] = set()

    while len(stack) > 0:
        current = [ch for ch in stack.pop()]

        for i, char in enumerate(current):
            if char in rules:
                for opt in rules[char]:
                    current[i] = opt
                    joined = ''.join(current)
                    current[i] = char

                    if joined == wanted:
                        return True

                    if joined not in checked:
                        stack.append(joined)

                    checked.add(joined)

    return False


def main() -> None:
    assert is_creatable("abc", "abc", {})
    assert not is_creatable("bc", "abc", {})
    assert is_creatable("abc", "abc", {"a": ["c", "d"]})
    assert not is_creatable("bbc", "abc", {"a": ["c", "d"]})
    assert is_creatable("aec", "abc",
                        {"a": ["e", "f"], "b": ["a", "f"]})
    assert is_creatable("fec", "abc",
                        {"a": ["e", "f"], "b": ["a", "f"]})
    assert is_creatable("bbb", "aaa", {"a": ["c"], "c": ["b"]})
    assert is_creatable("bcb", "aaa", {"a": ["c"], "c": ["b"]})
    assert is_creatable("ccc", "aaa", {"a": ["c"], "c": ["b"]})
    assert is_creatable("abcd", "aaaa",
                        {"a": ["b", "c", "d", "e"], "c": ["b"]})
    assert is_creatable("a", "a", {"a": ["b", "c"]})
    assert not is_creatable("aa", "bb",
                            {"b": ["c", "d", "e", "f"],
                             "c": ["d", "e", "f"],
                             "d": ["e", "f"],
                             "e": ["f"]})
    assert is_creatable("fd", "bc",
                        {"b": ["c", "d", "e"],
                         "c": ["d"],
                         "d": ["f"],
                         "e": ["f"]})
    assert is_creatable("bcc", "aab", {'a': ['b', 'c'], 'b': ['c', 'd'],
                                       'c': ['d', 'e'], 'd': ['e', 'f']})


if __name__ == '__main__':
    main()
