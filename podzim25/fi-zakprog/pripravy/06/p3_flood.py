from ib111 import week_06  # noqa

# «Flood fill» je algoritmus z oblasti rastrové grafiky, který
# vyplní souvislou jednobarevnou plochu novou barvou. Postupuje
# tak, že nejdříve na novou barvu obarví pozici, na které začíná,
# dále se pokusí obarvit její sousedy (pozice jiné než cílové barvy
# se neobarvují), a podobně pokračuje se sousedy těchto sousedů,
# atd. Zastaví se, dojde-li na okraj obrázku, nebo narazí na pixel,
# který nemá žádné nové stejnobarevné sousedy.
#
# Sousední pixely uvažujeme pouze ve čtyřech směrech, tj. ne
# diagonálně.

# Napište proceduru, která na vstupu dostane plochu reprezentovanou
# obdélníkovým seznamem seznamů (délky všech vnitřních seznamů jsou
# stejné), počáteční pozici (je zaručeno, že se bude jednat o platné
# souřadnice), a cílovou barvu, na kterou mají být vybrané pozice
# přebarveny.

Position = tuple[int, int]
Area = list[list[int]]


def get_neighbours(pos: Position, area: Area) -> list[Position]:

    row, col = pos
    neighbours: list[Position] = []

    for i in range(-1, 2, 2):
        new_row = row + i

        if len(area) > new_row >= 0:
            neighbours.append((new_row, col))
        else:
            neighbours.append((-1, -1))

    for i in range(-1, 2, 2):
        new_col = col + i

        if len(area[0]) > new_col >= 0:
            neighbours.append((row, new_col))
        else:
            neighbours.append((-1, -1))

    return neighbours  # [top, bottom, left, right]


def flood_fill(area: Area, start: Position, colour: int) -> None:

    flooded: set[Position] = set()
    to_flood: list[Position] = [start]

    start_r, start_c = start
    target: int = area[start_r][start_c]

    while len(to_flood) > 0:

        pos = to_flood.pop()
        row, col = pos

        area[row][col] = colour
        flooded.add(pos)

        for neighbour in get_neighbours(pos, area):
            if neighbour > (-1, -1) and neighbour not in flooded:
                n_row, n_col = neighbour

                if area[n_row][n_col] == target:
                    to_flood.append(neighbour)


def main() -> None:
    check_flood([[0]], (0, 0), 1, [[1]])
    check_flood([[0, 0, 1, 1, 1, 0]], (0, 3), 2, [[0, 0, 2, 2, 2, 0]])
    check_flood([[0, 0, 1, 1, 1, 0]], (0, 0), 2, [[2, 2, 1, 1, 1, 0]])
    check_flood([[1, 2, 3, 4], [1, 1, 1, 1], [2, 2, 2, 1], [5, 5, 1, 1]],
                (1, 1), 8,
                [[8, 2, 3, 4], [8, 8, 8, 8], [2, 2, 2, 8], [5, 5, 8, 8]])
    check_flood([[1, 2, 3, 4], [1, 1, 1, 1], [2, 2, 2, 1], [1, 5, 1, 1]],
                (1, 1), 8,
                [[8, 2, 3, 4], [8, 8, 8, 8], [2, 2, 2, 8], [1, 5, 8, 8]])


def check_flood(area: Area, start: Position,
                new_colour: int, expected_result: Area) -> None:
    flood_fill(area, start, new_colour)
    assert area == expected_result


if __name__ == '__main__':
    main()
