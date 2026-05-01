# Sony Iman Kurnia
# 552010125017
# 30 - April - 2026

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def binary_search(data, target):
    low = 0
    high = len(data) - 1
    count = 0

    while low <= high:
        count += 1
        mid = (low + high) // 2

        print(f"\nLangkah {count}")
        print(f"Data yang dicek sekarang: {data[mid]}")

        if data[mid] == target:
            print(" Angka ditemukan!")
            return mid, count
        elif data[mid] < target:
            print(" Angka yang dicari lebih besar, geser ke kanan")
            low = mid + 1
        else:
            print(" Angka yang dicari lebih kecil, geser ke kiri")
            high = mid - 1

    print("\n-> Angka tidak ditemukan")
    return -1, count


data = [23, 4, 42, 15, 8, 16]


while True:
    clear_screen()

    print("Program Implementasi Binary Search")
    print("Data:", data)

    try:
        target = int(input("Masukkan angka yang dicari: "))
    except ValueError:
        print("Input harus berupa angka!")
        input("Tekan Enter untuk lanjut...")
        continue

    posisi, langkah = binary_search(data, target)

    print("\nHasil:")
    print("Posisi:", posisi)
    print("Jumlah langkah:", langkah)

    ulang = input("\nMau input lagi? (y/n): ").lower()
    if ulang != 'y':
        print("Program selesai.")
        break