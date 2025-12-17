from ib111 import week_11  # noqa


# Napište čistou funkci, která na základě daného vzoru vytvoří
# množinu všech odpovídajících řetězců. Vzor je tvořený
# alfanumerickými znaky a navíc může obsahovat hranaté závorky –
# znaky ‹[› a ‹]›. Mezi těmito závorkami může stát libovolný počet
# přípustných znaků (krom samotných hranatých závorek) a na daném
# místě se ve výsledném řetězci může nacházet libovolný z těchto
# znaků. Například vzor ‹a[bc]d› reprezentuje řetězce ‹abd› a ‹acd›.

def resolve_template(template: str) -> set[str]:
    resolved: set[str] = set()
    resolve_template_rec(template, resolved)
    return resolved


def resolve_template_rec(template: str, resolved: set[str]) -> None:
    if template.split("]")[0] == template:
        resolved.add(template)
        return

    opts: list[str] = []
    before, after = "", ""
    inside, complete = False, False

    for char in template:
        if not complete:
            if char == "[":
                inside = True
            elif char == "]":
                inside = False
                complete = True
            elif inside:
                opts.append(char)
            else:
                before += char
        else:
            after += char

    for opt in opts:
        resolve_template_rec(before + opt + after, resolved)


def main() -> None:
    assert resolve_template("[]") == set()
    assert resolve_template("a") == {"a"}
    assert resolve_template("[abc]") == {"a", "b", "c"}
    assert resolve_template("a[bc]d") == {"abd", "acd"}
    assert resolve_template("[Hh]ello, [Ww]orld") \
        == {"Hello, World", "Hello, world", "hello, World", "hello, world"}
    assert resolve_template("[ab]x[cd]y[ef]") \
        == {"axcye", "axcyf", "axdye", "axdyf",
            "bxcye", "bxcyf", "bxdye", "bxdyf"}
    assert resolve_template("[abc]abc[ef]") \
        == {"aabce", "aabcf", "babce", "babcf", "cabce", "cabcf"}
    assert resolve_template("[ab][a][b][c][d]") \
        == {"aabcd", "babcd"}


if __name__ == '__main__':
    main()
