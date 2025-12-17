from ib111 import week_07  # noqa

# Jistě už jste někdy slyšeli o hře Tetris. Pokud ne, vítejte v civilizaci!
# Hledat můžete začít například tady: ‹https://duckduckgo.com/?q=tetris›.
# V tomto domácím úkolu si klon této hry naprogramujete.
#
# Abyste si hru mohli vyzkoušet (poté, co implementujete všechny níže
# uvedené metody), je vám k dispozici soubor ‹game_tetris.py›, který vložte do
# stejného adresáře, jako je soubor s vaším řešením, případně jej upravte
# dle komentářů na jeho začátku a spusťte.
# Hra se ovládá těmito klávesami:
#
# • pohyb doleva: šipka doleva nebo ‹A›,
# • pohyb doprava: šipka doprava nebo ‹D›,
# • pohyb dolů: šipka dolů nebo ‹S› (děje se také automaticky s nastavenou
#   prodlevou),
# • rychlý pád dolů: mezerník,
# • otočení proti směru hodinových ručiček: ‹Q› nebo Page Up,
# • otočení po směru hodinových ručiček: ‹E› nebo Page Down,
# • ukončení hry: ‹X›,
# • restart: ‹R›.
#
# Třída ‹Tetris›, kterou máte implementovat, reprezentuje stav hry, tj. obsah
# herní oblasti (již spadlé kostky), aktuálně padající blok, jeho pozici
# a aktuální skóre. Způsob reprezentace je na vás. Testy i grafické rozhraní
# používají ke komunikaci s vaší třídou pouze zde popsané metody.
#
# Rozměry herní oblasti budou zadány při inicializaci (funkci ‹__init__›).
# Všechny pozice mimo zadané rozměry považujeme za neprostupnou zeď.
# Souřadnice zde používáme ve tvaru (sloupec, řádek), přičemž pozice (0, 0)
# je v levém horním rohu herní oblasti. Čísla sloupců rostou zleva doprava,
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
# Přestože se v grafickém rozhraní používají pouze tetromina (tedy klasické
# tetrisové bloky), vaše řešení musí být obecné a fungovat s libovolnými tvary
# bloků.
#
# «Poznámka:» Protože za zeď považujeme i prostor „nad“ herní oblastí, může se
# v mnoha případech stát, že blok, který se nově objevil, nebude možné otočit,
# dokud se neposune o něco níže. Ačkoli reálné implementace tuto možnost
# většinou nějak ošetřují, zde pro zjednodušení nic takového neděláme
# a považujeme to za očekávané chování.

Position = tuple[int, int]
Game = list[list[int]]
Block = list[Position]

EMPTY, FILL, FALLING = 0, 1, 2


class Tetris:

    # Po inicializaci by měla být herní oblast prázdná, o zadaných rozměrech.
    # Není žádný padající blok a skóre je nastaveno na 0.

    def __init__(self, cols: int, rows: int):
        self.cols = cols
        self.rows = rows
        self.game: Game = [[0 for i in range(cols)] for i in range(rows)]
        self.score = 0

        self.falling_b: Block | None = None
        self.falling_pos: Position | None = None

    # debug print
    def d_print(self) -> None:
        for r in self.game:
            print(r)

    def check_bounds(self, x: int, y: int) -> bool:
        if x >= self.cols or 0 > x:
            return False
        if y >= self.rows or 0 > y:
            return False
        return True

    def check_pos(self, x: int, y: int) -> bool:
        return not (not self.check_bounds(x, y) or self.game[y][x] > EMPTY)

    def count_score(self) -> int:
        new = self.game.copy()
        count = 0

        for i, row in enumerate(self.game):
            if sum(row) == self.cols:
                new.pop(i)
                new.insert(0, [0 for j in range(self.cols)])
                count += 1

        self.game = new
        return count**2

    # Čistá metoda ‹get_score› vrátí aktuální skóre.

    def get_score(self) -> int:
        return self.score

    # Metoda-predikát ‹has_block› vrátí ‹True› právě tehdy, existuje-li
    # padající blok.

    def has_block(self) -> bool:
        return self.falling_b is not None

    # Metoda ‹add_block› přidá do hry padající blok na zadaných souřadnicích.
    # Pokud přidání bloku není možné (překrýval by se s již položenými
    # kostkami), metoda situaci nezmění a vrátí ‹False›; jinak vrátí ‹True›.
    # Metoda bude volána pouze tehdy, neexistuje-li žádný padající blok.
    # Seznam ‹block› nijak nemodifikujte. Pokud si ho hodláte někam uložit,
    # tak buďto zaříďte, aby se ani později nemodifikoval, nebo si vytvořte
    # jeho kopii.

    def add_block(self, block: list[Position],
                  col: int, row: int) -> bool:
        block_poses: list[Position] = []

        for a, b in block:
            x = col + a
            y = row + b

            if not self.check_pos(x, y):
                return False

            block_poses.append((x, y))

        for a, b in block_poses:
            self.game[b][a] = FALLING

        self.falling_b = block.copy()
        self.falling_pos = (col, row)

        return True

    def change_fblock(self, val: int) -> None:
        assert self.falling_pos is not None and self.falling_b is not None

        x, y = self.falling_pos

        for a, b in self.falling_b:
            self.game[y + b][x + a] = val

        self.falling_b = None
        self.falling_pos = None

    # Metoda ‹left› posune padající blok o jednu pozici doleva, je-li to možné.
    # Tato metoda, stejně jako všechny následující metody pohybu, bude volána
    # jen tehdy, existuje-li padající blok.

    def move(self, x_off: int, y_off: int) -> bool:
        assert self.falling_pos is not None and self.falling_b is not None

        x, y = self.falling_pos
        block = self.falling_b
        self.change_fblock(EMPTY)

        if not self.add_block(block, x + x_off, y + y_off):
            self.add_block(block, x, y)
            return False

        self.falling_pos = (x + x_off, y + y_off)
        return True

    def left(self) -> None:
        self.move(-1, 0)

    # Metoda ‹right› posune padající blok o jednu pozici doprava,
    # je-li to možné.

    def right(self) -> None:
        self.move(1, 0)

    # Metoda ‹rotate_cw› otočí padající blok po směru hodinových ručiček o 90
    # stupňů, je-li to možné.

    def rotate(self, clockwise: bool) -> None:
        assert self.falling_pos is not None and self.falling_b is not None
        x, y = self.falling_pos
        new_block: list[Position] = []

        for a, b in self.falling_b:
            new_a = -b if clockwise else b
            new_b = a if clockwise else -a
            new_block.append((new_a, new_b))

        old_block = self.falling_b
        self.change_fblock(EMPTY)

        if not self.add_block(new_block, x, y):
            self.add_block(old_block, x, y)

    def rotate_cw(self) -> None:
        self.rotate(True)

    # Metoda ‹rotate_ccw› otočí padající blok proti směru hodinových ručiček
    # o 90 stupňů, je-li to možné.

    def rotate_ccw(self) -> None:
        self.rotate(False)

    # Metoda ‹down› posune padající blok o jednu pozici směrem dolů.
    # Pokud takový posun není možný, kostky z padajícího bloku se napevno
    # umístí do herní oblasti; zcela zaplněné řádky se pak z oblasti vymažou
    # a skóre se zvýší o druhou mocninu počtu vymazaných řádků.

    def down(self) -> None:
        if not self.move(0, 1):
            self.change_fblock(FILL)
            self.score += self.count_score()

    # Metoda ‹drop› shodí padající blok směrem dolů (o tolik pozic, o kolik je
    # to možné). Kostky z padajícího bloku se pak napevno umístí do herní
    # oblasti; zcela zaplněné řádky se pak z oblasti vymažou a skóre se zvýší
    # o druhou mocninu počtu vymazaných řádků.

    def drop(self) -> None:
        assert self.falling_b is not None and self.falling_pos is not None
        max_move = self.rows
        x, y = self.falling_pos

        for a, b in self.falling_b:
            i = y + b
            current_move = 0

            while i < self.rows:
                if self.game[i][x + a] == FILL:
                    break

                i += 1
                current_move += 1

            max_move = min(max_move, current_move)

        max_move -= 1 if max_move > 0 else 0

        self.move(0, max_move)
        self.change_fblock(FILL)
        self.score += self.count_score()

    # Čistá metoda ‹tiles› vrátí seznam všech pozic, na nichž má být vykreslena
    # kostka – tedy jednak všechny položené kostky v herní oblasti, jednak
    # všechny kostky tvořící padající blok. Na pořadí pozic v seznamu nezáleží.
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
