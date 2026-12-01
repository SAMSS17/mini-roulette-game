score = 0
history = []


def add_result(guess, number, color, won):
    global score

    if won:
        score += 10

    result = {
        "tebakan": guess,
        "angka": number,
        "warna": color,
        "benar": won
    }

    history.append(result)


def show_score():
    print("\n=== SKOR PERMAINAN ===")
    print(f"Total poin: {score}")


def show_history():
    print("\n=== RIWAYAT PERMAINAN ===")

    if not history:
        print("Belum ada riwayat permainan.")
        return

    for index, result in enumerate(history, start=1):
        status = "Benar" if result["benar"] else "Salah"

        print(
            f"{index}. Tebakan: {result['tebakan']} | "
            f"Hasil: {result['angka']} ({result['warna']}) | "
            f"Status: {status}"
        )
