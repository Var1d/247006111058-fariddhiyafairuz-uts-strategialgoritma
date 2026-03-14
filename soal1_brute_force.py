import itertools
import math

# ============================================================
# UTS Strategi Algoritma - Soal 1: Brute Force Optimization
# Nama : Farid Dhiya Fairuz
# NIM  : 247006111058
# ============================================================

# Dataset dari NIM: 3 digit terakhir = 058
# a = 0, b = 5, c = 8
a, b, c = 0, 5, 8
n = 5 + a  # jumlah kota = 5

print("=" * 55)
print("  UTS Strategi Algoritma")
print("  Soal 1 - Brute Force Optimization (TSP)")
print("=" * 55)
print(f"  Nama : Farid Dhiya Fairuz")
print(f"  NIM  : 247006111058")
print(f"  a={a}, b={b}, c={c} | Jumlah kota: n={n}")
print("=" * 55)


# 1. Bangun matriks biaya
# Cost(i,j) = (|i-j|*a + b*j + c) mod 30 + 5
def hitung_biaya(i, j, a, b, c):
    return (abs(i - j) * a + b * j + c) % 30 + 5


biaya = {}
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if i == j:
            biaya[(i, j)] = 0
        else:
            biaya[(i, j)] = hitung_biaya(i, j, a, b, c)

print("\n[1] Matriks Biaya Antar Kota")
print("     ", end="")
for j in range(1, n + 1):
    print(f"  K{j}", end="")
print()
for i in range(1, n + 1):
    print(f"  K{i} |", end="")
    for j in range(1, n + 1):
        print(f"  {biaya[(i,j)]:2d}", end="")
    print()

# 2. Brute Force - coba semua permutasi
kota_lain = list(range(2, n + 1))
total_kemungkinan = math.factorial(n - 1)

print(f"\n[2] Jumlah kemungkinan rute = (n-1)! = {n-1}! = {total_kemungkinan}")
print("\n[3] Evaluasi semua rute:")

biaya_terbaik = float("inf")
rute_terbaik = None
semua_rute = []

for perm in itertools.permutations(kota_lain):
    rute = [1] + list(perm) + [1]
    total = sum(biaya[(rute[k], rute[k + 1])] for k in range(len(rute) - 1))
    semua_rute.append((total, rute))
    if total < biaya_terbaik:
        biaya_terbaik = total
        rute_terbaik = rute

semua_rute.sort()
for total, rute in semua_rute:
    tanda = " << MINIMUM" if total == biaya_terbaik and rute == rute_terbaik else ""
    print(f"  Rute {' -> '.join(map(str, rute))}: biaya = {total}{tanda}")

print(f"\n[4] Hasil Akhir")
print(f"  Rute terbaik : {' -> '.join(map(str, rute_terbaik))}")
print(f"  Detail biaya :")
for k in range(len(rute_terbaik) - 1):
    print(
        f"    Kota {rute_terbaik[k]} -> Kota {rute_terbaik[k+1]} = {biaya[(rute_terbaik[k], rute_terbaik[k+1])]}"
    )
print(f"  Total biaya minimum : {biaya_terbaik}")

print(f"\n[5] Kompleksitas Waktu: O((n-1)!) = O({n-1}!) = O({total_kemungkinan})")
print("=" * 55)
