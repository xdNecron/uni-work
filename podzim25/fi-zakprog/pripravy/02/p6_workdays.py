from ib111 import week_02  # noqa


# Napište funkci, která zjistí, kolik bude pracovních dnů v roce
# ‹year›. Dny v týdnu mají hodnoty 0–6 počínaje pondělím s hodnotou 0.
# Předpokládejte, že ‹year› je větší než 1600.

# České státní svátky jsou:
#
# │  datum │ svátek                                         │
# ├┄┄┄┄┄┄┄▻┼◅┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄│
# │   1.1. │ Den obnovy samostatného českého státu          │ day 1
# │      — │ Velký pátek                                    │
# │      — │ Velikonoční pondělí                            │
# │   1.5. │ Svátek práce                                   │
# │   8.5. │ Den vítězství                                  │
# │   5.7. │ Den slovanských věrozvěstů Cyrila a Metoděje   │
# │   6.7. │ Den upálení mistra Jana Husa                   │
# │  28.9. │ Den české státnosti                            │
# │ 28.10. │ Den vzniku samostatného československého státu │
# │ 17.11. │ Den boje za svobodu a demokracii               │
# │ 24.12. │ Štědrý den                                     │
# │ 25.12. │ 1. svátek vánoční                              │
# │ 26.12. │ 2. svátek vánoční                              │

# Přestupné roky: v některých letech se na konec února přidává 29.
# den. Jsou to roky, které jsou dělitelné čtyřmi, s výjimkou těch,
# které jsou zároveň dělitelné 100 a nedělitelné 400.

# Čistou funkci ‹first_day› můžete použít k tomu, abyste zjistili,
# na který den v týdnu padne 1. leden daného roku. Např.
# ‹first_day(2001)› vrátí nulu, protože rok 2001 začínal pondělím.

def first_day(year):
    assert 1601 <= year
    years = year - 1601
    offset = years + years // 4 - years // 100 + years // 400
    return offset % 7


def get_year_len(year):
    if year % 4 == 0:
        if (year % 100 != 0 or year % 400 == 0):
            return 366

    return 365


def workdays(year):

    fday = first_day(year)
    year_len = get_year_len(year)
    leap_control = -365 + year_len
    workday_c = -2  # including "hard-coded" holidays in the calendar

    # ---- ✨ HOLIDAYS ✨  ----
    # <holiday_name> = <n-th day of the year>

    jan_1 = 1
    may_1 = 121
    may_8 = 128
    jul_5 = 186
    jul_6 = 187
    sep_28 = 271
    oct_28 = 301
    nov_17 = 321
    dec_24 = 358
    dec_25 = 359
    dec_26 = 360

    for day in range(1, year_len + 1):
        curr_day = (fday + (day - 1)) % 7
        if curr_day < 5:
            if day == jan_1:
                continue
            if day == may_1 + leap_control:
                continue
            if day == may_8 + leap_control:
                continue
            if day == jul_5 + leap_control:
                continue
            if day == jul_6 + leap_control:
                continue
            if day == sep_28 + leap_control:
                continue
            if day == oct_28 + leap_control:
                continue
            if day == nov_17 + leap_control:
                continue
            if day == dec_24 + leap_control:
                continue
            if day == dec_25 + leap_control:
                continue
            if day == dec_26 + leap_control:
                continue
            workday_c += 1

    return workday_c


def main():
    assert workdays(2020) == 251
    assert workdays(2021) == 252
    assert workdays(2016) == 252
    assert workdays(2004) == 253
    assert workdays(1993) == 252
    assert workdays(1991) == 251
    assert workdays(1990) == 250
    assert workdays(1900) == 250
    assert workdays(2000) == 250
    assert workdays(1996) == 252


if __name__ == "__main__":
    main()
