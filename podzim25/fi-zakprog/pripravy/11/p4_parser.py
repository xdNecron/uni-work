from ib111 import week_11  # noqa


# V tomto úkolu budeme ze zadaného souboru číst vnořené odrážkové
# seznamy:
#
#  • každý seznam je uvozený jménem na samostatném řádku,
#  • po jméně následuje samotný seznam, přičemž každá odrážka je
#    opět na samostatném řádku,
#  • zanoření odrážky lze rozeznat podle počtu mezer před odrážkou
#    (znakem ‹-›): 1 mezera značí odrážku první úrovně, 2 mezery
#    odrážku druhé úrovně, atd.,
#  • mezi sousedními řádky se může úroveň zanoření zvýšit nejvýše
#    o jedna, snížit se ale může libovolně.
#
# Příklad zanořeného seznamu (v souboru je takových několik,
# oddělených prázdným řádkem):
#
#    List 1
#     - Item 1
#      - Item 1.1
#      - Item 1.2
#       - Item 1.2.1
#        - Item 1.2.1.1
#      - Item 1.3
#       - Item 1.3.1
#     - Item 2
#
# Seznam budeme na výstupu reprezentovat dvěma třídami:
#
#  • ‹Item› reprezentuje odrážku s textem v atributu ‹text› a
#    případným podseznamem v atributu ‹sublists›,
#  • ‹Itemize› pak reprezentuje seznam jako celek, se jménem
#    ‹name› a odrážkami první úrovně v seznamu ‹items›.
#
# Tyto třídy nijak nemodifikujte.

class Item:
    def __init__(self, text: str):
        self.text: str = text
        self.sublists: list[Item] = []


class Itemize:
    def __init__(self, name: str):
        self.name: str = name
        self.items: list[Item] = []


# Implementujte podprogram ‹parse_lists›, který vrátí seznam
# instancí třídy ‹Itemize›, které přečte ze souboru s názvem
# ‹filename›.  Můžete předpokládat, že soubor obsahuje pouze správně
# formátované seznamy a mezi každými dvěma seznamy je jeden prázdný
# řádek.

def parse_lists(filename: str) -> list[Itemize]:
    with open(filename, "r") as f:
        contents: list[str] = f.read().split("\n")

    lists: list[Itemize] = []
    parents: list[Itemize | Item] = []
    levels: list[int] = []

    for line in contents:
        new_level = level(line)

        if new_level == 0 and line != "":
            new: Itemize = Itemize(line)
            lists.append(new)
            parents.append(new)
            levels.append(0)
        elif new_level > 0:
            new_item: Item = Item(line.split("- ")[1])

            while levels[-1] >= new_level:
                parents.pop()
                levels.pop()

            parent = parents[-1]

            if isinstance(parent, Itemize):
                parent.items.append(new_item)
            else:
                parent.sublists.append(new_item)

            parents.append(new_item)
            levels.append(new_level)

    return lists


def level(item: str) -> int:
    i = 0
    for char in item:
        if char != " ":
            return i
        i += 1
    return 0


def main() -> None:
    # this will overwrite any zz.list_parser.txt file you might have
    # in the current directory!
    with open("zz.list_parser.txt", "w") as file:
        file.write("first_list\n"
                   " - Item 1\n"
                   " - Item 2\n"
                   "  - Item 2.1\n"
                   "  - Item 2.2\n"
                   " - Item 3\n"
                   "\n"
                   "second_list\n"
                   " - Item 1\n"
                   "  - Item 1.1\n"
                   " - Item 2\n"
                   "  - Item 2.1\n"
                   "\n"
                   "third_list\n"
                   " - Item 1\n"
                   "  - Item 1.1\n"
                   "   - Item 1.1.1\n"
                   "    - Item 1.1.1.1\n")

    l1, l2, l3 = parse_lists("zz.list_parser.txt")

    check_l1(l1)
    check_l2(l2)
    check_l3(l3)


def check_l1(itemize: Itemize) -> None:
    assert itemize.name == "first_list"
    i1, i2, i3 = itemize.items
    i21, i22 = i2.sublists

    assert len(i1.sublists) == 0
    assert len(i3.sublists) == 0

    assert i1.text == "Item 1"
    assert i2.text == 'Item 2'
    assert i21.text == "Item 2.1"
    assert i22.text == "Item 2.2"
    assert i3.text == "Item 3"


def check_l2(itemize: Itemize) -> None:
    assert itemize.name == "second_list"
    i1, i2 = itemize.items
    i11, = i1.sublists
    i21, = i2.sublists

    assert i1.text == "Item 1"
    assert i11.text == "Item 1.1"
    assert i2.text == "Item 2"
    assert i21.text == "Item 2.1"


def check_l3(itemize: Itemize) -> None:
    assert itemize.name == "third_list"
    i1, = itemize.items
    i2, = i1.sublists
    i3, = i2.sublists
    i4, = i3.sublists
    assert i4.text == "Item 1.1.1.1"
    assert len(i4.sublists) == 0


if __name__ == '__main__':
    main()
