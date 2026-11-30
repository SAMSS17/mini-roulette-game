import random

RED_NUMBERS = {
    1, 3, 5, 7, 9, 12, 14, 16, 18,
    19, 21, 23, 25, 27, 30, 32, 34, 36
}
BLACK_NUMBERS = set(range(1, 37)) - RED_NUMBERS


def spin_roulette():
    return random.randint(0, 36)


def get_color(number):
    if number == 0:
        return "hijau"
    if number in RED_NUMBERS:
        return "merah"
    if number in BLACK_NUMBERS:
        return "hitam"
    raise ValueError("Angka harus berada di antara 0 dan 36.")
