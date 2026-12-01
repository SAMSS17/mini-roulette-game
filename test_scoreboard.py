import scoreboard


def test_add_result():
    scoreboard.score = 0
    scoreboard.history.clear()

    scoreboard.add_result("merah", 1, "merah", True)

    assert scoreboard.score == 10
    assert len(scoreboard.history) == 1

    scoreboard.add_result("hitam", 3, "merah", False)

    assert scoreboard.score == 10
    assert len(scoreboard.history) == 2


def test_history_data():
    scoreboard.score = 0
    scoreboard.history.clear()

    scoreboard.add_result("hijau", 0, "hijau", True)

    result = scoreboard.history[0]

    assert result["tebakan"] == "hijau"
    assert result["angka"] == 0
    assert result["warna"] == "hijau"
    assert result["benar"] is True


if __name__ == "__main__":
    test_add_result()
    test_history_data()
    print("Semua pengujian scoreboard berhasil.")
