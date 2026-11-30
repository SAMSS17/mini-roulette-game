score = 0
history = []


def add_result(guess, number, color, won):
    global score

    if won:
        score += 10

    history.append({
        "tebakan": guess,
        "angka": number,
        "warna": color,
        "benar": won
    })


def show_score():
    print(f"Total poin: {score}")


def show_history():
    if not history:
        print("Belum ada riwayat permainan.")
        return

    print("\n=== RIWAYAT PERMAINAN ===")
    for index, result in enumerate(history, start=1):
        status = "Benar" if result["benar"] else "Salah"
        print(
            f"{index}. Tebakan: {result['tebakan']} | "
            f"Hasil: {result['angka']} ({result['warna']}) | {status}"
        )
