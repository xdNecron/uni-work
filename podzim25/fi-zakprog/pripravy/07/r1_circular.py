from ib111 import week_07  # noqa


# V této úloze naprogramujeme lehce modifikovaný jednosměrně
# zřetězený seznam (ten standardní znáte z přednášky a z řešeného
# příkladu ‹sorted_list.py›). Rozdíl bude spočívat v tom, že
# poslední odkaz v seznamu nebude ‹None› jako dříve, ale bude
# ukazovat na hlavu, čím seznam uzavře do kruhu. Třída ‹Node›
# reprezentuje jeden uzel. Zvažte, jakého typu by měl být její
# atribut ‹next›.

class Node:
    def __init__(self, value: int) -> None:
        self.next = None
        self.value = value


# Následuje třída ‹CircularList›, která má jediný povinný atribut,
# ‹head›, který ukazuje na hlavu seznamu. V prázdném seznamu by měla
# být v ‹head› uložena hodnota ‹None›. Hned po vytvoření
# reprezentuje instance třídy ‹CircularList› právě prázdný seznam.
# Naznačené metody nechť se chovají následovně:
#
#  • ‹insert› vloží novou hodnotu na začátek seznamu
#  • ‹last› vrátí poslední «uzel» (nikoliv hodnotu)
#
# Tyto metody nepotřebují nijak procházet seznam hodnot.
#
# Metody ‹split_by_value› a ‹split_by_node› rozdělí stávající seznam
# na dva kratší seznamy, a to tak, že uzly od hlavy až k uzlu
# popsaného parametrem (včetně) ponechá ve stávajícím seznamu, a ze
# zbytku vytvoří nový seznam, který vrátí. Pořadí uzlů (a tedy i
# hodnot) musí zůstat zachováno. Metoda ‹split_by_value› seznam
# rozdělí na prvním výskytu zadané hodnoty. Vstupní podmínky:
#
#  • hodnota předaná metodě ‹split_by_value› musí být v seznamu
#    aspoň jednou přítomna,
#  • uzel předaný metodě ‹split_by_node› patří tomuto seznamu.
#
# Příklad: uvažme hodnotu ‹lst› typu ‹CircularList›, která obsahuje
# prvky 4, 5, 1, 2, 3 a 7. Po provedení příkazu ‹new = lst.split(5)›
# zbudou v seznamu ‹lst› pouze hodnoty 4 a 5, zatímco seznam ‹new›
# bude mít prvky 1, 2, 3 a 7.

class CircularList:

    def __init__(self) -> None:
        self.head = None
        self.tail = self.head

    def insert(self, value: int) -> None:
        node = Node(value)

        if self.head is None:
            self.tail = node

        node.next = self.head
        self.head = node
        self.tail.next = node

    def last(self) -> Node | None:
        return self.tail

    def split_by_value(self, value: int) -> 'CircularList':
        new: 'CircularList' = CircularList()
        current: Node = self.head

        while current.value != value:
            current = current.next

        if current.next is self.head:
            new.head = None
        else:
            new.head = current.next

        self.tail.next = new.head
        self.tail = current
        self.tail.next = self.head

        return new

    def split_by_node(self, node: Node) -> 'CircularList':
        return self.split_by_value(node.value)


def main() -> None:
    test_init()
    test_last()
    test_split_by_node()
    test_split_by_value()


def test_split_by_value() -> None:
    c_list = make_list([4, 3, 2, 1])
    new = c_list.split_by_value(3)
    assert c_list.head is not None
    assert c_list.head.value == 4
    assert c_list.head.next is not None
    assert c_list.head.next.value == 3
    assert c_list.head.next.next is c_list.head

    assert new.head is not None
    assert new.head.value == 2
    assert new.head.next is not None
    assert new.head.next.value == 1
    assert new.head.next.next is new.head


def test_split_by_node() -> None:
    c_list = make_list([1, 2, 3, 4])
    assert c_list.head is not None
    new = c_list.split_by_node(c_list.head.next)

    assert c_list.head is not None
    assert c_list.head.value == 1
    assert c_list.head.next.value == 2
    assert c_list.head.next.next is c_list.head

    assert new.head is not None
    assert new.head.value == 3
    assert new.head.next.value == 4
    assert new.head.next.next is new.head

    c_list = make_list([1])
    assert c_list.head is not None
    new = c_list.split_by_node(c_list.head)

    assert c_list.head is not None
    assert c_list.head.value == 1
    assert c_list.head.next is c_list.head
    assert c_list.last() is c_list.head

    assert new.head is None
    assert new.last() is None

    c_list = make_list([1, 2, 3, 4])
    node = c_list.last()
    assert node is not None
    new = c_list.split_by_node(node)

    assert c_list.head is not None
    assert c_list.head.value == 1
    assert c_list.head.next.value == 2
    assert c_list.head.next.next.value == 3
    assert c_list.head.next.next.next.value == 4

    assert new.head is None
    assert new.last() is None


def test_last() -> None:
    c_list = CircularList()
    assert c_list.head is None
    assert c_list.last() is None

    c_list = make_list([-2])
    assert c_list.head is c_list.last()

    c_list = make_list([4, 2, 3, 1])
    node = c_list.last()
    assert node is not None
    assert c_list.head is node.next
    assert node.value == 1


def test_init() -> None:
    c_list = make_list([-2])
    assert c_list.head is not None
    assert c_list.head is c_list.head.next
    assert c_list.head.value == -2

    c_list = make_list([4, 2, 3, 1])
    assert c_list.head is not None
    assert c_list.head.value == 4
    assert c_list.head.next.value == 2
    assert c_list.head.next.next.value == 3
    assert c_list.head.next.next.next.value == 1
    assert c_list.head.next.next.next.next is c_list.head


def make_list(values: list[int]) -> 'CircularList':
    lst = CircularList()
    values.reverse()
    for value in values:
        lst.insert(value)
    return lst


if __name__ == "__main__":
    main()
