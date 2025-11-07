from ib111 import week_02  # noqa


# Napište predikát ‹is_visa›, který je pravdivý, reprezentuje-li
# číslo ‹number› platné číslo platební karty VISA, tj. začíná
# cifrou 4, má 13, 16, nebo 19 cifer a zároveň je platným číslem
# platební karty (viz příklad ‹credit›).


def is_valid_card(number):

    total = 0
    digit_id = 0

    while number // 10**digit_id != 0:
        curr_digit = (number // 10**digit_id) % 10

        if (digit_id + 1) % 2 == 1:
            total += curr_digit
        else:
            mul = 2*curr_digit
            total += mul - 9 if mul > 9 else mul

        digit_id += 1

    return total % 10 == 0


def is_visa(number):

    if not is_valid_card(number):
        return False

    exp = 0

    while number // 10**exp > 0:

        digit = (number // 10**exp) % 10
        exp += 1

    if digit == 4:
        for i in range(13, 20, 3):
            if exp % i == 0:
                return True

        return False

    return False


# Dále napište predikát ‹is_mastercard›, který je pravdivý,
# reprezentuje-li číslo ‹number› platné číslo platební karty
# MasterCard, tj. začíná prefixem 50–55, nebo 22100–27209, má 16
# cifer a zároveň je platným číslem platební karty.


def is_mastercard(number):

    if not is_valid_card(number):
        return False

    for i in range(16):
        if number // 10**i == 0:
            return False

    pref = number // 10**11

    if 22100 <= pref <= 27209:
        return True

    pref //= 1000

    if 50 <= pref <= 55:
        return True

    return False


def main():
    assert is_visa(4111111111111111)
    assert is_visa(4012888888881881)
    assert is_visa(4988438843884305)
    assert is_visa(4646464646464644)
    assert is_visa(4199350000000002)
    assert is_visa(4222222222222)
    assert is_visa(4111111111111111110)

    assert not is_visa(411111111111116)
    assert not is_visa(5500000000000004)
    assert not is_visa(4929300836739328)

    assert is_mastercard(5500000000000004)
    assert is_mastercard(5555555555554444)
    assert is_mastercard(5105105105105100)
    assert is_mastercard(5424000000000015)
    assert is_mastercard(2223520443560010)
    assert is_mastercard(5101180000000007)
    assert is_mastercard(2222400070000005)

    assert not is_mastercard(4012888888881881)
    assert not is_mastercard(22004000700000003)
    assert not is_mastercard(5624000000000013)
    assert not is_mastercard(2721000030000016)
    assert not is_mastercard(5101180000000000003)


if __name__ == "__main__":
    main()
