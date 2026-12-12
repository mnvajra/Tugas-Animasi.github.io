"""
Simple Brute Force Simulator
----------------------------
An offline, educational demonstration of exhaustive password guessing.
This program only compares guesses with a string stored in local memory.
It does not connect to websites, APIs, accounts, or remote systems.
"""

from itertools import product
from string import ascii_lowercase, digits
from time import perf_counter


def brute_force_demo(target: str, max_length: int = 4) -> None:
    charset = ascii_lowercase + digits

    if not target:
        print("Target tidak boleh kosong.")
        return

    if len(target) > max_length:
        print(f"Target terlalu panjang untuk demo ini (maksimal {max_length} karakter).")
        return

    if any(char not in charset for char in target):
        print("Gunakan hanya huruf kecil (a-z) dan angka (0-9).")
        return

    attempts = 0
    start = perf_counter()

    print("\n[+] Memulai simulasi lokal...")
    print("[!] Tidak ada koneksi jaringan atau percobaan login sungguhan.\n")

    for length in range(1, max_length + 1):
        for candidate_tuple in product(charset, repeat=length):
            candidate = "".join(candidate_tuple)
            attempts += 1

            if candidate == target:
                elapsed = perf_counter() - start
                print("[SUCCESS] Password simulasi ditemukan!")
                print(f"Password : {candidate}")
                print(f"Percobaan: {attempts:,}")
                print(f"Waktu    : {elapsed:.6f} detik")
                return

    elapsed = perf_counter() - start
    print("[FAILED] Target tidak ditemukan dalam batas simulasi.")
    print(f"Percobaan: {attempts:,}")
    print(f"Waktu    : {elapsed:.6f} detik")


def main() -> None:
    print("=" * 48)
    print("       SIMPLE BRUTE FORCE SIMULATOR")
    print("=" * 48)
    print("Demo offline untuk tujuan pembelajaran.")
    print("Karakter yang didukung: a-z dan 0-9")
    print("Panjang maksimum: 4 karakter\n")

    target = input("Masukkan password target simulasi: ").strip()
    brute_force_demo(target)


if __name__ == "__main__":
    main()
