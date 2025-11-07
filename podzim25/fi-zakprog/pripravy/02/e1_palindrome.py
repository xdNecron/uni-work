from ib111 import week_02  # noqa


# Napište predikát, který ověří, zda je číslo ‹number› palindrom,
# zapíšeme-li jej v desítkové soustavě. Palindrom se vyznačuje tím,
# že je stejný při čtení zleva i zprava.

def get_digit(number, k):
    return (number // 10 ** k) % 10


def get_digit_count(number):
    count = 0
    i = number

    while i != 0:
        i //= 10
        count += 1

    return count


def is_palindrome(number):

    c_digits = get_digit_count(number)

    i_max = c_digits // 2 if c_digits % 2 == 0 else (c_digits // 2) + 1

    for i in range(0, i_max):
        if get_digit(number, i) != get_digit(number,
                                             (c_digits - 1) - i):
            return False

    return True


def main():
    assert is_palindrome(7)
    assert is_palindrome(1221)
    assert is_palindrome(12121)
    assert not is_palindrome(1212)
    assert not is_palindrome(12345)


if __name__ == "__main__":
    main()
