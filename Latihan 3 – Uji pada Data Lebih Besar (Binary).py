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

        # tampil ringkas
        if count <= 5:
            print(f"Langkah {count}: cek index {mid}, nilai = {data[mid]}")
        elif count == 6:
            print("...")

        if data[mid] == target:
            jenis = "Genap" if data[mid] % 2 == 0 else "Ganjil"

            # tampilkan langkah terakhir jika sudah lebih dari 5
            if count > 5:
                print(f"Langkah {count}: cek index {mid}, nilai = {data[mid]}")

            print(f"\nAngka ditemukan di index {mid} ({jenis})")
            return mid, count, jenis

        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    print("\n-> Angka tidak ditemukan")
    return -1, count, None

data = list(range(1, 101))

ganjil = [x for x in data if x % 2 != 0]
genap = [x for x in data if x % 2 == 0]

clear_screen()

print("Program Implementasi Binary Search\n")

while True:
    print("\nData Ganjil:")
    print(ganjil)

    print("\nData Genap:")
    print(genap)

    try:
        target = int(input("\nMasukkan angka yang dicari: "))
    except ValueError:
        print("Input harus berupa angka!")
        input("Tekan Enter untuk lanjut...")
        continue

    posisi, langkah, jenis = binary_search(data, target)

    print("\nHasil:")
    print("Posisi:", posisi)
    print("Jumlah langkah:", langkah)

    if posisi != -1:
        print("Jenis angka:", jenis)

    ulang = input("\nMau input lagi? (y/n): ").lower()
    if ulang != 'y':
        print("Program selesai.")
        break