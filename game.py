import random

def main():
    print("Selamat datang di permainan Batu-Gunting-Kertas!")
    while True:
        player_choice = input("Pilih salah satu: batu, gunting, atau kertas: ").lower()
        if player_choice not in ['batu', 'gunting', 'kertas']:
            print("Pilihan tidak valid. Silakan pilih batu, gunting, atau kertas.")
            continue

        computer_choice = random.choice(['batu', 'gunting', 'kertas'])
        print(f"Komputer memilih: {computer_choice}")

        if player_choice == computer_choice:
            print("Hasil: Seri!")
        elif (player_choice == 'batu' and computer_choice == 'gunting') or \
             (player_choice == 'gunting' and computer_choice == 'kertas') or \
             (player_choice == 'kertas' and computer_choice == 'batu'):
            print("Hasil: Anda menang!")
        else:
            print("Hasil: Komputer menang!")

        play_again = input("Apakah Anda ingin bermain lagi? (y/n): ").lower()
        if play_again != 'y':
            print("Terima kasih telah bermain!")
            break

if __name__ == "__main__":
    main()