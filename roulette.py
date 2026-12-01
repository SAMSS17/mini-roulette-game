import random

RED_NUMBERS = {
    1, 3, 5, 7, 9, 12, 14, 16, 18,
    19, 21, 23, 25, 27, 30, 32, 34, 36
}

BLACK_NUMBERS = set(range(1, 37)) - RED_NUMBERS


def spin_roulette():
    return random.randint(0, 36)


def is_valid_number(number):
    return (
        isinstance(number, int)
        and not isinstance(number, bool)
        and 0 <= number <= 36
    )


def get_color(number):
    if not is_valid_number(number):
        raise ValueError("Angka harus berupa bilangan bulat 0-36.")

    if number == 0:
        return "hijau"
    elif number in RED_NUMBERS:
        return "merah"
    else:
        return "hitam"
