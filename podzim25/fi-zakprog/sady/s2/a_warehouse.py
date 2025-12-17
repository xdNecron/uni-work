from ib111 import week_05  # noqa


# V tomto úkolu se budeme zabývat skladem zboží. Zboží je ve skladu uloženo po
# balících, které reprezentujeme trojicemi hodnot: množství (počet jednotek)
# zboží, jednotková cena zboží a datum exspirace. Všechny tři hodnoty budou
# vždy kladná celá čísla, přičemž datum exspirace bude vždy zadáno tak,
# aby jeho zápis v desítkové soustavě byl ve formátu ‹YYYYMMDD› dle ISO 8601.

Package = tuple[int, int, int]  # amount, price, expiration date
OpenPackage = list[int]

# Obsah skladu budeme reprezentovat seznamem balíků, přičemž tento seznam bude
# vždy seřazen sestupně dle data exspirace. (Je zájmem společnosti, které sklad
# patří, aby se jako první prodaly balíky, jejichž konec trvanlivosti se blíží;
# přitom balíky budeme prodávat od konce seznamu.)
#
# Nejprve implementujte funkci ‹remove_expired›, která ze skladu odstraní
# všechny balíky s prošlou trvanlivostí (tj. ty, jejichž datum exspirace
# předchází dnešnímu datu ‹today›, které je zadáno stejně jak je popsáno výše).
# Funkce vrátí seznam odstraněných balíků v opačném pořadí, než byly umístěny
# ve skladu.


def remove_expired(warehouse: list[Package],
                   today: int) -> list[Package]:

    expired: list[Package] = []

    for i in range(len(warehouse.copy()) - 1, -1, -1):
        _, _, date = warehouse[i]

        if date < today:
            expired.append(warehouse.pop())

    return expired


# Dále pak implementujte funkci ‹try_sell›, která uskuteční prodej při zadaném
# maximálním množství ‹max_amount› a zadané maximální průměrné jednotkové ceně
# ‹max_price›. Přitom je cílem prodat co nejvíce zboží (v rámci respektování
# zadaných limitů). Prodávat je možno jak celé balíky, tak i jen jejich části;
# je tedy dovoleno existující balík rozbalit a odebrat z něj jen několik
# jednotek zboží (tím vlastně z jednoho balíku vzniknou dva – jeden zůstane ve
# skladu, druhý se dostane ke kupci). Je ovšem třeba postupovat tak, že se
# balíky odebírají pouze z konce seznamu reprezentujícího sklad – tj. není
# možno prodat balík (nebo jeho část), aniž by předtím byly prodány všechny
# balíky nacházející se v seznamu za ním. Funkce vrátí seznam balíků, které se
# dostaly ke kupci, a to v tom pořadí, jak se postupně ze skladu odebíraly.
#
# Pro příklad uvažujme sklad s následujícími balíky (datum exspirace zde
# neuvádíme, horní číslo je množství, spodní cena; pořadí balíků odpovídá
# seřazení seznamu, prodáváme tedy „zprava“):
#
#  ╭─────╮  ╭─────╮  ╭─────╮  ╭─────╮
#  │ 200 │  │  90 │  │ 100 │  │  42 │
#  ├─────┤  ├─────┤  ├─────┤  ├─────┤
#  │ 158 │  │  14 │  │  17 │  │  9  │
#  ╰─────╯  ╰─────╯  ╰─────╯  ╰─────╯
#     D        C        B        A
#
# • Pokud by přišel požadavek na prodej s maximálním množstvím 500 a maximální
#   průměrnou jednotkovou cenou 9, pak se prodá pouze celý balík ‹A›.
# • Pokud by místo toho byla požadovaná maximální průměrná cena 12, pak se
#   prodá celý balík ‹A› a 25 jednotek zboží z balíku ‹B›.
#   (Balík ‹B› se tedy rozdělí: ve skladu zůstane balík s množstvím 75, ke
#   kupci se dostane balík s množstvím 25.)
# • Pokud by byla požadovaná maximální průměrná cena 14, pak se prodá celý
#   balík ‹A› a 70 jednotek zboží z balíku ‹B›.
# • Pokud by byla požadovaná maximální průměrná cena 15, pak se prodají celé
#   balíky ‹A›, ‹B› a ‹C›.
# • Pokud by byla požadovaná maximální průměrná cena 16, pak se prodají celé
#   balíky ‹A›, ‹B›, ‹C› a dvě jednotky zboží z balíku ‹D›.
# • Konečně pro maximální průměrnou cenu 81 se prodají všechny balíky.

def average_from_list(source: list[OpenPackage]) -> float:

    total_price: int = 0
    total_count: int = 0

    for elem in source:
        total_price += elem[0] * elem[1]
        total_count += elem[0]

    res = total_price / float(total_count) if total_count > 0 \
        else 0.0

    return res


def try_sell(warehouse: list[Package],
             max_amount: int, max_price: int) -> list[Package]:

    package_count = len(warehouse)
    process: list[list[int]] = []
    sell: list[Package] = []
    tried_selling = 0

    for _ in range(package_count):
        package = warehouse.pop()
        count, price, _ = package

        process.append([count, price])
        tried_selling += count

        sell.append(package)

    current_price = average_from_list(process)

    while tried_selling > max_amount or current_price > max_price \
            and len(sell) > 0:
        orig_count, price, doe = sell.pop()
        tried_selling -= orig_count
        can_sell_whole = False

        process[-1][0] = 1
        current_price = average_from_list(process)
        process[-1][0] = orig_count

        if current_price <= max_price:
            current_price = average_from_list(process)

            while current_price > max_price:
                process[-1][0] -= 1
                current_price = average_from_list(process)

            if process[-1][0] == orig_count and tried_selling < max_amount:
                can_sell_whole = True

        sell_limit = orig_count

        if tried_selling < max_amount and tried_selling < orig_count:
            sell_limit = max_amount - tried_selling

        will_sell = sell_limit if sell_limit < process[-1][0] \
            else process[-1][0]

        if process[-1][0] > 0 and process[-1][0] < orig_count:
            sell.append((will_sell, price, doe))
            warehouse.append((orig_count - will_sell, price, doe))
        elif process[-1][0] == orig_count:
            if not can_sell_whole:
                warehouse.append((orig_count, price, doe))
            else:
                if sell_limit < orig_count:
                    sell.append((sell_limit, price, doe))
                    warehouse.append((orig_count - sell_limit, price, doe))
                else:
                    sell.append((orig_count, price, doe))

        process.pop()

    return sell


def main() -> None:
    pkgD = (200, 158, 20771023)
    pkgC = (90, 14, 20220202)
    pkgB = (100, 17, 20220202)
    pkgA = (42, 9, 20211111)
    pkgs = [pkgD, pkgC, pkgB, pkgA]

    store = pkgs.copy()
    assert try_sell(store, 500, 9) == [pkgA]
    assert store == [pkgD, pkgC, pkgB]

    store = pkgs.copy()
    assert try_sell(store, 500, 12) == [pkgA, (25, 17, 20220202)]
    assert store == [pkgD, pkgC, (75, 17, 20220202)]

    store = pkgs.copy()
    assert try_sell(store, 500, 14) == [pkgA, (70, 17, 20220202)]
    assert store == [pkgD, pkgC, (30, 17, 20220202)]

    store = pkgs.copy()
    assert try_sell(store, 500, 15) == [pkgA, pkgB, pkgC]
    assert store == [pkgD]

    store = pkgs.copy()
    assert try_sell(store, 500, 16) == [pkgA, pkgB, pkgC, (2, 158, 20771023)]
    assert store == [(198, 158, 20771023)]

    store = pkgs.copy()
    assert try_sell(store, 500, 81) == [pkgA, pkgB, pkgC, pkgD]
    assert store == []

    store = [pkgA, pkgC, pkgB, pkgD]
    assert try_sell(store, 500, 81) == [pkgD, pkgB, pkgC, pkgA]
    assert store == []


if __name__ == '__main__':
    main()
