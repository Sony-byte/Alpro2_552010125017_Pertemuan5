# Sony Iman Kurnia
# 552010125017
# 30 - April - 2026

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def linear_search(data, target):
    count = 0
    for i in range(len(data)):
        count += 1

        if count <= 5:
            print(f"Langkah {count}: mengecek index {i}, nilai = {data[i]}")
        elif count == 6:
            print("...")

        if data[i] == target:
            jenis = "Genap" if data[i] % 2 == 0 else "Ganjil"

            if count > 5:
                print(f"Langkah {count}: mengecek index {i}, nilai = {data[i]}")

            print(f"\nDitemukan di index {i} ({jenis})")
            return i, count, jenis

    print("\nData tidak ditemukan")
    return -1, count, None


data = list(range(1, 101))
ganjil = [x for x in data if x % 2 != 0]
genap = [x for x in data if x % 2 == 0]

clear_screen()

print("Program Implementasi Linear Search\n")

while True:
    print("\nData Ganjil:")
    print(ganjil)

    print("\nData Genap:")
    print(genap)

    target = int(input("\nMasukkan angka yang dicari: "))

    posisi, langkah, jenis = linear_search(data, target)

    print("\nHasil:")
    print("Posisi:", posisi)
    print("Jumlah langkah:", langkah)

    if posisi != -1:
        print("Jenis angka:", jenis)

    ulang = input("\nMau input lagi? (y/n): ").lower()
    if ulang != 'y':
        print("Program selesai.")
        break