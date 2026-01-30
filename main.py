# main.py

def get_sum(a: int, b: int) -> int:
    return a + b


def count_capital_letters(s: str) -> int:
    return sum(1 for ch in s if ch.isupper())


def decode_string(s: str) -> str:
    s_lower = s.lower()
    result = ""
    for ch in s_lower:
        result += "(" if s_lower.count(ch) == 1 else ")"
    return result


def get_odd_count(digits: str) -> int:
    even_digits = {"2", "4", "6", "8"}
    return sum(1 for ch in digits if ch in even_digits)


def check_access(has_keycard: bool, has_fingerprint: bool, is_alarm: bool, is_daylight: bool) -> bool:
    if is_alarm:
        return False
    return bool(has_fingerprint or (has_keycard and is_daylight))


if __name__ == "__main__":
    print("\nЗадание 1")
    print("get_sum(1, 2) =", get_sum(1, 2))
    print("get_sum(2, 2) =", get_sum(2, 2))
    print("\nЗадание 2")
    print('count_capital_letters("Hello World") =', count_capital_letters("Hello World"))
    print('count_capital_letters("   A   ") =', count_capital_letters("   A   "))
    print("\nЗадание 3")
    print('decode_string("din") =', decode_string("din"))
    print('decode_string("recede") =', decode_string("recede"))
    print('decode_string("Success") =', decode_string("Success"))
    print('decode_string("(( @") =', decode_string("(( @"))
    print("\nЗадание 4")
    print('get_odd_count("2468") =', get_odd_count("2468"))
    print('get_odd_count("13579") =', get_odd_count("13579"))
    print('get_odd_count("01234567") =', get_odd_count("01234567"))
    print("\nЗадание 5")
    print("Тест 1 (Ключ, день, нет тревоги):", check_access(True, False, False, True))
    print("Тест 2 (Ключ, ночь, нет тревоги):", check_access(True, False, False, False))
    print("Тест 3 (Палец, ночь, нет тревоги):", check_access(False, True, False, False))
    print("Тест 4 (Палец, день, но ЕСТЬ тревога):", check_access(False, True, True, True))
    print("Тест 5 (Ключ И палец, день, нет тревоги):", check_access(True, True, False, True))
    print("Тест 6 (Ничего нет):", check_access(False, False, False, True))
