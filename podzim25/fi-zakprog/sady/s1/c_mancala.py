from ib111 import week_03  # noqa


# «Mankala¹» je souborné označení deskových her pro dva hráče, jejichž
# společným znakem je přemisťování kuliček (kamínků, pecek, apod.) mezi důlky.
# V tomto domácím úkolu si naprogramujete jednoduchou variantu takové hry –
# pravidla jsou inspirována hrou «Kalaha²», resp. jednou z jejích obměn.
#
# ¹ ‹https://en.wikipedia.org/wiki/Mancala›
# ² ‹https://en.wikipedia.org/wiki/Kalah›

# Hrací deska sestává z dvou řad menších důlků (jejich počet je parametrem
# hry, viz níže) a dvou větších důlků vlevo a vpravo. Vypadá tedy např. takto
# (počet menších důlků v každé řadě je zde šest):
#
#  ╭───────╮╭───╮╭───╮╭───╮╭───╮╭───╮╭───╮╭───────╮
#  │       ││ M ││ L ││ K ││ J ││ I ││ H ││       │
#  │   N   │╰───╯╰───╯╰───╯╰───╯╰───╯╰───╯│       │
#  │       │╭───╮╭───╮╭───╮╭───╮╭───╮╭───╮│   G   │
#  │       ││ A ││ B ││ C ││ D ││ E ││ F ││       │
#  ╰───────╯╰───╯╰───╯╰───╯╰───╯╰───╯╰───╯╰───────╯
#
# Hru hrají dva hráči, kteří sedí proti sobě. Každému hráči patří menší
# důlky na jeho straně a větší důlek vpravo – tento větší důlek nazýváme
# hráčovou «bankou». Na začátku hry je v každém menším důlku předem určený
# počet kuliček (toto je druhý parametr hry), banky jsou prázdné. Hra probíhá
# po kolech, přičemž se hráči střídají. Průběh každého kola je následující:
#
# • Hráč si vybere jeden ze svých menších důlků, který obsahuje nějaké
#   kuličky. Pokud jsou všechny důlky hráče prázdné, hra končí (viz níže).
# • Hráč vezme všechny kuličky z vybraného důlku a začne je po jedné
#   rozdělovat do následujících důlků proti směru hodinových ručiček, včetně
#   svého banku, ale «ne do banku soupeře».
#   Pokud tedy např. spodní hráč vzal kuličky z důlku C, pak je bude postupně
#   rozdělovat do důlků D, E, F, G, H, I, J, K, L, M, A, B, C, atd., dokud
#   mu nějaké kuličky budou zbývat.
# • Pokud při rozdělování padla poslední kulička do prázdného menšího důlku
#   na straně aktuálního hráče «a jeho oponent má v protějším důlku nějaké
#   kuličky», sebere hráč svou poslední kuličku a «všechny» kuličky
#   v protějším důlku a přesune je do své banky.
# • Pokud při rozdělování padla poslední kulička do hráčovy banky, v dalším
#   kole hraje tentýž hráč znovu; v opačném případě se hráči vystřídají.
#
# Hra končí, když má hráč, který je na tahu, všechny menší důlky prázdné.
# Jeho protivník si pak přesune všechny kuličky ze svých menších důlků do své
# banky. Vyhrává ten hráč, který má v bance více kuliček.
#
# Hrací desku reprezentujeme pomocí dvou seznamů nezáporných celých čísel.
# Každý seznam představuje důlky jednoho z hráčů (postupně zleva doprava
# z hráčova pohledu), přičemž počet kuliček v bance hráče je posledním prvkem
# seznamu. Desce naznačené výše tedy odpovídají seznamy ‹[A, B, C, D, E, F, G]›
# a ‹[H, I, J, K, L, M, N]›.
#
# Abyste si hru mohli vyzkoušet (poté, co úlohu vyřešíte), je vám k dispozici
# soubor ‹game_mancala.py›, který vložte do stejného adresáře, jako je soubor
# s vaším řešením, případně jej upravte dle komentářů na jeho začátku
# a spusťte.  Kliknutím na jeden z důlků se provede tah, klávesa ‹R› hru
# resetuje a ‹Q› ukončí.
#
# Implementujte nejprve čistou funkci ‹init›, která vrátí dvojici seznamů
# reprezentujících hrací desku se ‹size› menšími důlky, v nichž je na začátku
# ‹start› kuliček. Banky obou hráčů jsou prázdné. Předpokládejte, že ‹size›
# i ‹start› jsou kladná celá čísla.

def init(size, start):
    field = [start for i in range(size)]
    field.append(0)

    return (field, field.copy())


# Dále napište proceduru ‹play›, která odehraje jedno kolo hry. Parametr
# ‹our› je seznam reprezentující stranu aktuálního hráče, parametr ‹their›
# je seznam reprezentující stranu protivníka. Předpokládejte, že tyto seznamy
# mají stejnou délku větší než 1 a že obsahují pouze nezáporná celá čísla.
# Parametr ‹position› (celé číslo) určuje, který důlek se má vybrat (0 je
# důlek nejvíce vlevo z pohledu hráče).
#
# Pokud je ‹position› mimo platný rozsah, procedura nic nemodifikuje a vrátí
# konstantu ‹INVALID_POSITION›. Pokud je ‹position› indexem prázdného důlku,
# procedura nic nemodifikuje a vrátí konstantu ‹EMPTY_POSITION›.
# Jinak procedura modifikuje seznamy dle pravidel hry a vrátí buď konstantu
# ‹PLAY_AGAIN› nebo ‹ROUND_OVER›, podle toho, jestli má aktuální hráč hrát
# znovu nebo už skončil. Tyto konstanty jsou už definovány; nijak je neměňte.

INVALID_POSITION = 0
EMPTY_POSITION = 1
ROUND_OVER = 2
PLAY_AGAIN = 3


def play(our, their, position):

    field_len = len(our)

    if position < 0 or position >= field_len - 1:
        return INVALID_POSITION

    stone_count = our[position]

    if stone_count == 0:
        return EMPTY_POSITION

    game = [our, their]
    bank_id = field_len - 1

    steps = position + 1
    our[position] = 0

    while stone_count > 0:

        pos = steps % field_len
        field = (steps // field_len) % 2

        is_bank = pos == bank_id
        is_empty = game[field][pos] == 0
        grab_opposing = (stone_count == 1
                         and field == 0
                         and not is_bank
                         and is_empty)

        opp_ind = field_len - 2 - pos
        opposing = game[1][opp_ind]

        if not (field == 1 and is_bank):

            if grab_opposing and opposing != 0:
                game[1][opp_ind] = 0
                game[0][bank_id] += opposing + 1
            else:
                game[field][pos] += 1

            stone_count -= 1

        steps += 1

    if field == 0 and pos == bank_id:
        return PLAY_AGAIN

    return ROUND_OVER


def main():
    # --- init ---

    assert init(6, 3) \
        == ([3, 3, 3, 3, 3, 3, 0], [3, 3, 3, 3, 3, 3, 0])

    assert init(9, 7) \
        == ([7, 7, 7, 7, 7, 7, 7, 7, 7, 0], [7, 7, 7, 7, 7, 7, 7, 7, 7, 0])

    # --- play ---

    our = [3, 0, 6, 0]
    their = [3, 3, 3, 0]
    assert play(our, their, -1) == INVALID_POSITION
    assert our == [3, 0, 6, 0]
    assert their == [3, 3, 3, 0]

    our = [3, 0, 6, 0]
    their = [3, 3, 3, 0]
    assert play(our, their, 0) == PLAY_AGAIN
    assert our == [0, 1, 7, 1]
    assert their == [3, 3, 3, 0]

    our = [3, 0, 6, 0]
    their = [3, 3, 3, 0]
    assert play(our, their, 1) == EMPTY_POSITION
    assert our == [3, 0, 6, 0]
    assert their == [3, 3, 3, 0]

    our = [3, 0, 6, 0]
    their = [3, 3, 3, 0]
    assert play(our, their, 2) == ROUND_OVER
    assert our == [4, 0, 0, 6]
    assert their == [4, 0, 4, 0]

    our = [3, 0, 6, 0]
    their = [3, 3, 3, 0]
    assert play(our, their, 3) == INVALID_POSITION
    assert our == [3, 0, 6, 0]
    assert their == [3, 3, 3, 0]

    our = [0, 4, 0]
    their = [0, 0, 0]
    assert play(our, their, 1) == ROUND_OVER
    assert their == [1, 0, 0]

    our = [1, 0, 0]
    their = [0, 0, 0]
    assert play(our, their, 0) == ROUND_OVER
    assert our == [0, 1, 0]


if __name__ == '__main__':
    main()
