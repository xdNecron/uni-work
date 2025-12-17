from ib111 import week_07  # noqa

# Jistě už jste někdy slyšeli o hře Tetris. Pokud ne, vítejte v civilizaci!
# Hledat můžete začít například tady: ‹https://duckduckgo.com/?q=tetris›.
# V tomto domácím úkolu si klon této hry naprogramujete.
#
# Abyste si hru mohli vyzkoušet (poté, co implementujete všechny níže
# uvedené metody), je vám k dispozici soubor ‹game_tetris.py›, který vložte do
# stejného adresáře, jako je soubor s vaším řešením, případně jej upravte
# dle komentářů na jeho začátku a spusťte.
# Hra se ovládá těmito klávesami:
#
# • pohyb doleva: šipka doleva nebo ‹A›,
# • pohyb doprava: šipka doprava nebo ‹D›,
# • pohyb dolů: šipka dolů nebo ‹S› (děje se také automaticky s nastavenou
#   prodlevou),
# • rychlý pád dolů: mezerník,
# • otočení proti směru hodinových ručiček: ‹Q› nebo Page Up,
# • otočení po směru hodinových ručiček: ‹E› nebo Page Down,
# • ukončení hry: ‹X›,
# • restart: ‹R›.
#
# Třída ‹Tetris›, kterou máte implementovat, reprezentuje stav hry, tj. obsah
# herní oblasti (již spadlé kostky), aktuálně padající blok, jeho pozici
# a aktuální skóre. Způsob reprezentace je na vás. Testy i grafické rozhraní
# používají ke komunikaci s vaší třídou pouze zde popsané metody.
#
# Rozměry herní oblasti budou zadány při inicializaci (funkci ‹__init__›).
# Všechny pozice mimo zadané rozměry považujeme za neprostupnou zeď.
# Souřadnice zde používáme ve tvaru (sloupec, řádek), přičemž pozice (0, 0)
# je v levém horním rohu herní oblasti. Čísla sloupců rostou zleva doprava,
# čísla řádků shora dolů.
#
# Padající bloky reprezentujeme seznamem relativních souřadnic, přičemž (0, 0)
# je střed otáčení. Tedy např. ‹[(-1, 0), (0, 0), (1, 0), (0, 1)]› je tetromino
# tvaru T otočené směrem dolů, které se bude otáčet kolem své prostřední
# kostky. Blok ‹[(-1, -1), (0, -1), (1, -1), (0, 0)]› má stejný tvar, ale otáčí
# se kolem své „spodní nožičky“. Střed otáčení nemusí být nutně součástí bloku,
# např. ‹[(-1, -1), (-1, 0), (-1, 1), (0, 1)]› je tetromino tvaru L, které se
# otáčí kolem prázdného místa ve svém rohu.
#
# Přestože se v grafickém rozhraní používají pouze tetromina (tedy klasické
# tetrisové bloky), vaše řešení musí být obecné a fungovat s libovolnými tvary
# bloků.
#
# «Poznámka:» Protože za zeď považujeme i prostor „nad“ herní oblastí, může se
# v mnoha případech stát, že blok, který se nově objevil, nebude možné otočit,
# dokud se neposune o něco níže. Ačkoli reálné implementace tuto možnost
# většinou nějak ošetřují, zde pro zjednodušení nic takového neděláme
# a považujeme to za očekávané chování.

Position = tuple[int, int]
Game = list[list[int]]

EMPTY, FILL, FALLING = 0, 1, 2

class Tetris:

    # Po inicializaci by měla být herní oblast prázdná, o zadaných rozměrech.
    # Není žádný padající blok a skóre je nastaveno na 0.

    def __init__(self, cols: int, rows: int):
        self.rows = rows
        self.cols = cols
        self.game: Game = [[0 for i in range(cols)] for i in range(rows)]
        self.score: int = 0

        self.falling: list[Position] | None = None
        self.falling_pos: Position | None = None

    # for debugging purposes
    def d_print(self) -> None:
        for r in self.game:
           print(r)

    def check_bounds(self, x: int, y: int) -> bool:
        if x >= self.cols or 0 > x:
            return False

        if y >= self.rows or 0 > y:
            return False

        return True

    # Čistá metoda ‹get_score› vrátí aktuální skóre.

    def get_score(self) -> int:
        return self.score

    # Metoda-predikát ‹has_block› vrátí ‹True› právě tehdy, existuje-li
    # padající blok.

    def has_block(self) -> bool:
        return self.falling is not None

    # Metoda ‹add_block› přidá do hry padající blok na zadaných souřadnicích.
    # Pokud přidání bloku není možné (překrýval by se s již položenými
    # kostkami), metoda situaci nezmění a vrátí ‹False›; jinak vrátí ‹True›.
    # Metoda bude volána pouze tehdy, neexistuje-li žádný padající blok.
    # Seznam ‹block› nijak nemodifikujte. Pokud si ho hodláte někam uložit,
    # tak buďto zaříďte, aby se ani později nemodifikoval, nebo si vytvořte
    # jeho kopii.

    def add_block(self, block: list[Position],
                  col: int, row: int) -> bool:

        new_game = self.game.copy()

        if not self.check_bounds(col, row):
            return False

        for a, b in block:
            y = row + b
            x = col + a

            if not self.check_bounds(x, y):
                print("WOAH")
                return False

            if self.game[y][x] > EMPTY:
                return False
            else:
                new_game[y][x] = FALLING

        self.game = new_game
        self.falling = block.copy()
        self.falling_pos = (col, row)

        return True

    # Metoda ‹left› posune padající blok o jednu pozici doleva, je-li to možné.
    # Tato metoda, stejně jako všechny následující metody pohybu, bude volána
    # jen tehdy, existuje-li padající blok.

    def move(self, x_off: int, y_off: int) -> bool:
        cur_x, cur_y = self.falling_pos
        new_game = self.game.copy()

        for a, b in self.falling:
            x = cur_x + a
            y = cur_y + b

            new_game[y][x] = EMPTY

        block = self.falling
        self.falling = None
        backup = self.game
        self.game = new_game

        if self.add_block(block, cur_x + x_off, cur_y + y_off):
            self.d_print()
            return True

        self.falling = block
        self.game = backup

        return False

    def left(self) -> None:
        self.move(-1, 0)

    # Metoda ‹right› posune padající blok o jednu pozici doprava,
    # je-li to možné.

    def right(self) -> None:
        self.move(1, 0)

    # Metoda ‹rotate_cw› otočí padající blok po směru hodinových ručiček o 90
    # stupňů, je-li to možné.

    def rotate(self, clockwise: bool) -> None:
        new_block: list[Position] = []
        new_game = self.game.copy()
        x, y = self.falling_pos

        for a, b in self.falling:
            pos_x = x + a
            pos_y = y + b

            new_a = -b
            new_b = a

            if not clockwise:
                new_a = b
                new_b = -a

            if not self.check_bounds(x + new_b, y + new_a) or \
               self.game[y + new_a][x + new_b] == FILL:
                return

            new_game[pos_y][pos_x] = EMPTY
            new_block.append((new_a, new_b))

        for a, b in new_block:
            new_game[y + b][x + a] = FALLING

        self.falling = new_block

    def rotate_cw(self) -> None:
        self.rotate(True)

    # Metoda ‹rotate_ccw› otočí padající blok proti směru hodinových ručiček
    # o 90 stupňů, je-li to možné.

    def rotate_ccw(self) -> None:
        self.rotate(False)

    # Metoda ‹down› posune padající blok o jednu pozici směrem dolů.
    # Pokud takový posun není možný, kostky z padajícího bloku se napevno
    # umístí do herní oblasti; zcela zaplněné řádky se pak z oblasti vymažou
    # a skóre se zvýší o druhou mocninu počtu vymazaných řádků.

    def down(self) -> None:
        if not self.move(0, 1):
            pass

    # Metoda ‹drop› shodí padající blok směrem dolů (o tolik pozic, o kolik je
    # to možné). Kostky z padajícího bloku se pak napevno umístí do herní
    # oblasti; zcela zaplněné řádky se pak z oblasti vymažou a skóre se zvýší
    # o druhou mocninu počtu vymazaných řádků.

    def drop(self) -> None:

        while self.move(0, 1):
            continue

        self.d_print()
        print(self.falling_pos)

    # Čistá metoda ‹tiles› vrátí seznam všech pozic, na nichž má být vykreslena
    # kostka – tedy jednak všechny položené kostky v herní oblasti, jednak
    # všechny kostky tvořící padající blok. Na pořadí pozic v seznamu nezáleží.
    # Tuto metodu používají jak testy pro ověření správnosti implementace,
    # tak grafické rozhraní pro vykreslení hry.

    def tiles(self) -> list[Position]:
        res: list[Position] = []

        for y, row in enumerate(self.game):
            for x, cell in enumerate(row):
                if cell > EMPTY:
                    res.append((x, y))

        return res


def main() -> None:
    tetris = Tetris(10, 22)

    assert tetris.get_score() == 0
    assert not tetris.has_block()
    assert tetris.tiles() == []

    block_s = [(1, -1), (0, -1), (0, 0), (-1, 0)]

    assert not tetris.add_block(block_s, 4, 0)
    assert not tetris.has_block()

    assert tetris.add_block(block_s, 4, 1)
    assert tetris.has_block()
    print(tetris.tiles())
    assert set(tetris.tiles()) == {(3, 1), (4, 0), (4, 1), (5, 0)}
    assert len(tetris.tiles()) == 4

    tetris.down()
    assert tetris.has_block()
    assert set(tetris.tiles()) == {(3, 2), (4, 1), (4, 2), (5, 1)}
    assert len(tetris.tiles()) == 4

    tetris.left()
    assert tetris.has_block()
    assert set(tetris.tiles()) == {(2, 2), (3, 1), (3, 2), (4, 1)}
    assert len(tetris.tiles()) == 4

    tetris.right()
    assert tetris.has_block()
    assert set(tetris.tiles()) == {(3, 2), (4, 1), (4, 2), (5, 1)}
    assert len(tetris.tiles()) == 4

    tetris.right()
    assert tetris.has_block()
    assert set(tetris.tiles()) == {(4, 2), (5, 1), (5, 2), (6, 1)}
    assert len(tetris.tiles()) == 4

    tetris.rotate_cw()
    assert tetris.has_block()
    assert set(tetris.tiles()) == {(5, 1), (5, 2), (6, 2), (6, 3)}
    assert len(tetris.tiles()) == 4

    tetris.rotate_ccw()
    assert tetris.has_block()
    assert set(tetris.tiles()) == {(4, 2), (5, 1), (5, 2), (6, 1)}
    assert len(tetris.tiles()) == 4

    tetris.rotate_ccw()
    assert tetris.has_block()
    assert set(tetris.tiles()) == {(4, 1), (4, 2), (5, 2), (5, 3)}
    assert len(tetris.tiles()) == 4

    tetris.drop()
    assert not tetris.has_block()
    assert set(tetris.tiles()) == {(4, 19), (4, 20), (5, 20), (5, 21)}
    assert len(tetris.tiles()) == 4

    assert tetris.get_score() == 0
    assert block_s == [(1, -1), (0, -1), (0, 0), (-1, 0)]


if __name__ == '__main__':
    main()
