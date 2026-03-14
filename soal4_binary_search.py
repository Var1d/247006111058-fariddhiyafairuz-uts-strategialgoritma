import math

# ============================================================
# UTS Strategi Algoritma - Soal 4: Decrease and Conquer
# Nama : Farid Dhiya Fairuz
# NIM  : 247006111058
# ============================================================

# Dataset dari NIM: 3 digit terakhir = 058
# a = 0, b = 5, c = 8
a, b, c = 0, 5, 8
n = 40 + 5 * a + b  # jumlah buku = 45
target = (a + b + c) * 4  # target = 52

print("=" * 60)
print("  UTS Strategi Algoritma")
print("  Soal 4 - Decrease and Conquer (Binary Search)")
print("=" * 60)
print(f"  Nama : Farid Dhiya Fairuz")
print(f"  NIM  : 247006111058")
print(f"  a={a}, b={b}, c={c} | n={n}, target={target}")
print("=" * 60)

# 1. Bangun dataset ID buku
# ID(i) = i * (a+2) + c
id_buku = [i * (a + 2) + c for i in range(1, n + 1)]

print(f"\n[1] Dataset ID Buku")
print(f"  ID(i) = i * {a+2} + {c}")
print(f"  ID(1)  = {id_buku[0]}")
print(f"  ID(2)  = {id_buku[1]}")
print(f"  ...")
print(f"  ID({n}) = {id_buku[-1]}")
print(f"  Total: {n} buku, range ID: {id_buku[0]} s/d {id_buku[-1]}")
print(f"\n  Target yang dicari: ID = {target}")

# 2. Binary Search iteratif dengan trace
print(f"\n[2] Proses Binary Search")
print(
    f"  {'Step':>5} | {'lo':>4} | {'hi':>4} | {'mid':>4} | {'ID[mid]':>8} | Keterangan"
)
print("  " + "-" * 55)

kiri, kanan = 0, n - 1
langkah = 1
posisi = -1

while kiri <= kanan:
    tengah = (kiri + kanan) // 2
    val = id_buku[tengah]

    if val == target:
        ket = "DITEMUKAN!"
        print(
            f"  {langkah:>5} | {kiri:>4} | {kanan:>4} | {tengah:>4} | {val:>8} | {ket}"
        )
        posisi = tengah
        break
    elif target < val:
        ket = f"target < ID[mid], cari kiri  -> hi = {tengah-1}"
        print(
            f"  {langkah:>5} | {kiri:>4} | {kanan:>4} | {tengah:>4} | {val:>8} | {ket}"
        )
        kanan = tengah - 1
    else:
        ket = f"target > ID[mid], cari kanan -> lo = {tengah+1}"
        print(
            f"  {langkah:>5} | {kiri:>4} | {kanan:>4} | {tengah:>4} | {val:>8} | {ket}"
        )
        kiri = tengah + 1
    langkah += 1

print(f"\n[3] Hasil Pencarian")
if posisi >= 0:
    print(f"  Target {target} DITEMUKAN")
    print(f"  Indeks (0-based) : {posisi}")
    print(f"  Nomor buku ke-   : {posisi + 1}")
    print(f"  Jumlah langkah   : {langkah}")
else:
    print(f"  Target {target} TIDAK DITEMUKAN dalam dataset")

maks_iter = math.ceil(math.log2(n))
print(f"\n[4] Maksimum Iterasi")
print(f"  ceil(log2({n})) = ceil({math.log2(n):.4f}) = {maks_iter} langkah")

print(f"\n[5] Analisis Kompleksitas")
print(f"  Recurrence : T(n) = T(n/2) + O(1)")
print(f"  Master Theorem Case 2: T(n) = O(log n)")
print(f"  Untuk n={n}: maks {maks_iter} perbandingan")
print("=" * 60)
