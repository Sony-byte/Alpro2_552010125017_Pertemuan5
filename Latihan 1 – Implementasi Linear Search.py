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
        print(f"Langkah {count}: mengecek index {i}, nilai = {data[i]}")

        if data[i] == target:
            print(f" Ditemukan di index {i}")
            return i, count

    print(" Data tidak ditemukan")
    return -1, count
 

data = [4, 8, 15, 16, 23, 42]

while True:
    clear_screen() 
    print("Program Implementasi Linear Search")
    print("Data:", data)

    target = int(input("Masukkan angka yang dicari: "))

    posisi, langkah = linear_search(data, target)

    print("\nHasil:")
    print("Posisi:", posisi)
    print("Jumlah langkah:", langkah)

    ulang = input("\nMau input lagi? (y/n): ").lower()
    if ulang != 'y':
        print("Program selesai.")
        break