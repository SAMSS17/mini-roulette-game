
from roulette import spin_roulette, get_color
from scoreboard import add_result, show_score, show_history


def show_rules():
    print("\n=== ATURAN PERMAINAN ===")
    print("1. Pilih salah satu warna: merah, hitam, atau hijau.")
    print("2. Angka roulette berkisar dari 0 sampai 36.")
    print("3. Tebakan yang benar mendapatkan 10 poin.")
    print("4. Tidak ada taruhan atau uang dalam permainan.")


def play_game():
    print("\nPilih warna: merah, hitam, atau hijau")
    guess = input("Tebakan: ").strip().lower()

    if guess not in ("merah", "hitam", "hijau"):
        print("Pilihan warna tidak tersedia.")
        return

    number = spin_roulette()
    color = get_color(number)

    print(f"Hasil: {number} ({color})")

    won = guess == color
    if won:
        print("Tebakan benar! Kamu mendapat 10 poin.")
    else:
        print("Tebakan belum tepat.")

    add_result(guess, number, color, won)


def main():
    while True:
        print("\n=== MINI ROULETTE ===")
        print("1. Mulai permainan")
        print("2. Lihat skor")
        print("3. Lihat riwayat")
        print("4. Aturan permainan")
        print("5. Keluar")

        choice = input("Pilih menu: ").strip()

        if choice == "1":
            play_game()
        elif choice == "2":
            show_score()
        elif choice == "3":
            show_history()
        elif choice == "4":
            show_rules()
        elif choice == "5":
            print("Permainan selesai.")
            break
        else:
            print("Menu tidak valid.")


if __name__ == "__main__":
    main()
