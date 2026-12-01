from roulette import spin_roulette, get_color, is_valid_number


def test_spin_roulette():
    for _ in range(100):
        number = spin_roulette()
        assert 0 <= number <= 36


def test_valid_number():
    assert is_valid_number(0)
    assert is_valid_number(36)
    assert not is_valid_number(-1)
    assert not is_valid_number(37)
    assert not is_valid_number(2.5)
    assert not is_valid_number(True)


def test_get_color():
    assert get_color(0) == "hijau"
    assert get_color(1) == "merah"
    assert get_color(2) == "hitam"
    assert get_color(36) == "merah"


if __name__ == "__main__":
    test_spin_roulette()
    test_valid_number()
    test_get_color()
    print("Semua pengujian berhasil.")
