from ib111 import week_02  # noqa


# Napište funkci, která spočítá počet pátků 13. v daném roce ‹year›.
# Parametr ‹day_of_week› udává den v týdnu, na který v daném roce
# padne 1. leden. Dny v týdnu mají hodnoty 0–6, počínaje pondělím
# s hodnotou 0.
#
# Přestupné roky: v některých letech se na konec února přidává 29.
# den. Jsou to roky, které jsou dělitelné čtyřmi, s výjimkou těch,
# které jsou zároveň dělitelné 100 a nedělitelné 400.

def first_day(year):
    assert 1601 <= year
    years = year - 1601
    offset = years + years // 4 - years // 100 + years // 400
    return offset % 7


def is_leap_year(year):
    if year % 4 == 0:
        if (year % 100 != 0 or year % 400 == 0):
            return True

    return False


def get_month_day_count(month, leap):

    if month % 2 == 0:
        if month == 2:
            return 29 if leap else 28

        return 31 if month > 7 else 30

    return 31 if month < 8 else 30


def fridays(year, day_of_week):

    is_leap = is_leap_year(year)
    day_count = 0
    friday_count = 0

    for month in range(1, 13):
        day_count += 13

        if (day_of_week + (day_count - 1)) % 7 == 4:
            friday_count += 1

        day_count += get_month_day_count(month, is_leap) - 13

    return friday_count


def main():
    assert fridays(2020, 2) == 2
    assert fridays(2019, 1) == 2
    assert fridays(2018, 0) == 2
    assert fridays(2017, 6) == 2
    assert fridays(2016, 4) == 1
    assert fridays(2015, 3) == 3
    assert fridays(2012, 6) == 3
    assert fridays(2000, 5) == 1
    assert fridays(1996, 0) == 2
    assert fridays(1643, 3) == 3
    assert fridays(1501, 1) == 2


if __name__ == "__main__":
    main()
