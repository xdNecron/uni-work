from ib111 import week_03  # noqa


# «FreeCell¹» je pasiánsová karetní hra, kterou možná znáte jako součást
# operačních systémů jisté společnosti se sídlem v Redmondu. Ve hře se používá
# klasický balíček 52 karet se čtyřmi barvami (suits) a třinácti hodnotami
# (ranks) od esa po krále. Hrací pole obsahuje:
#
# • volná pole (cells) – typicky čtyři, ve variantách jedno až deset,
# • domácí pole (foundations) – vždy přesně čtyři, do každého z nich se
#   odkládají karty ve stejné barvě, postupně od esa po krále,
# • sloupce (cascades) – typicky osm, ve variantách čtyři až deset;
#   do sloupců se na začátku rozdají všechny karty.
#
# ¹ ‹https://en.wikipedia.org/wiki/FreeCell›
#
# Povolené přesuny karet jsou následující:
#
# • je možno přesouvat karty z volných polí a spodní karty sloupců;
# • na prázdné volné pole a do prázdného sloupce je možno položit libovolnou
#   kartu;
# • na prázdné domácí pole je možno položit eso libovolné barvy;
# • na kartu v domácím poli je možno položit kartu stejné barvy s hodnotou
#   přesně o jednu vyšší;
# • na spodní kartu sloupce je možno položit další kartu, pokud je její
#   hodnota přesně o jednu nižší a pokud se její barva liší (ve smyslu
#   červená / černá).
#
# Karty budeme reprezentovat jako dvojice ‹(rank, suit)›, kde rank je
# jedno z čísel 1 až 13 (pro karty s hodnotami 1, 11, 12, 13 máme níže
# zavedeny konstanty) a suit je jedno z čísel 0 až 3 (postupně reprezentující
# srdce, kára, piky a kříže; níže opět reprezentované konstantami).
# Zde uvedené konstanty nijak neměňte.

ACE, JACK, QUEEN, KING = 1, 11, 12, 13
HEARTS, DIAMONDS, CLUBS, SPADES = 0, 1, 2, 3


# Implementujte predikát ‹can_move›, tj. jestli je v zadané situaci možné
# provést přesun nějaké karty. Situace je reprezentována třemi seznamy,
# jejichž prvky jsou buď karty nebo ‹None›.
#
# • ‹cascades› je seznam spodních karet sloupců (‹None› je prázdný sloupec),
# • ‹cells› je seznam karet na volných polích (‹None› je prázdné pole),
# • ‹foundation› je seznam horních karet na domácích polích (‹None› je opět
#   prázdné pole).
#
# Předpokládejte, že vstupní situace je skutečnou situací ve hře (např. není
# možné, aby se někde objevila stejná karta dvakrát).

def are_same_color(s1, s2):
    c1 = 0 if s1 == SPADES or s1 == CLUBS else 1
    c2 = 0 if s2 == SPADES or s2 == CLUBS else 1

    return c1 == c2


def check_cascades(card, cascades):
    c_r, c_s = card

    for i in cascades:
        if i is None:
            if c_r == KING:
                return True
            continue

        r, s = i

        if not are_same_color(c_s, s) and r - c_r == 1:
            return True

    return False


def check_foundation(card, foundation):
    c_r, c_s = card

    for i in foundation:

        if i is None:
            if c_r == ACE:
                return True
            continue

        r, s = i

        if are_same_color(c_s, s) and c_r - r == 1:
            return True

    return False


def check_cells(cells):

    for i in cells:
        if i is None:
            return True

    return False


def can_move(cascades, cells, foundation):

    for c in cells:
        if c is None:
            continue

        if check_cascades(c, cascades) or check_foundation(c, foundation):
            return True

    for c in cascades:
        if c is None:
            continue

        if check_cells(c) or check_foundation(c, foundation):
            return True

    return False


def main():
    cascades = [(2, HEARTS), (3, HEARTS), (7, CLUBS), (8, CLUBS)]
    cells = [(2, CLUBS), (3, CLUBS), (4, CLUBS)]
    foundations = [None, None, None, None]
    assert can_move(cascades, cells, foundations)

    cells = [(2, DIAMONDS), (3, DIAMONDS), (4, DIAMONDS)]
    assert not can_move(cascades, cells, foundations)

    cascades = [None, None, None, None]
    cells = [None, None, None, None, None, None, None, None]
    foundations = [(KING, HEARTS), (KING, DIAMONDS), (KING, SPADES)]
    assert not can_move(cascades, cells, foundations)


if __name__ == '__main__':
    main()
