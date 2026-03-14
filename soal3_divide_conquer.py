# ============================================================
# UTS Strategi Algoritma - Soal 3: Divide and Conquer
# Nama : Farid Dhiya Fairuz
# NIM  : 247006111058
# ============================================================

# Dataset dari NIM: 3 digit terakhir = 058
# a = 0, b = 5, c = 8
a, b, c = 0, 5, 8
n = 10 + a + b  # jumlah data = 15

print("=" * 60)
print("  UTS Strategi Algoritma")
print("  Soal 3 - Divide and Conquer (Maximum Subarray)")
print("=" * 60)
print(f"  Nama : Farid Dhiya Fairuz")
print(f"  NIM  : 247006111058")
print(f"  a={a}, b={b}, c={c} | Jumlah data: n={n}")
print("=" * 60)

# 1. Bangun dataset
# P(i) = (i*a*b - c*i) mod 40 - 10
keuntungan = []
for i in range(1, n + 1):
    val = (i * a * b - c * i) % 40 - 10
    keuntungan.append(val)

print(f"\n[1] Dataset Perubahan Keuntungan")
print(f"  P(i) = (i*{a}*{b} - {c}*i) mod 40 - 10")
for i in range(n):
    print(f"  P({i+1:2d}) = {keuntungan[i]:4d}", end="")
    if (i + 1) % 5 == 0:
        print()
print(f"\n  Array: {keuntungan}")

# 2. Divide and Conquer
kedalaман = [0]  # untuk indent recursion tree


def max_lintas(arr, lo, mid, hi):
    """Cari subarray maksimum yang melintasi titik tengah."""
    sum_kiri = float("-inf")
    total = 0
    idx_kiri = mid
    for i in range(mid, lo - 1, -1):
        total += arr[i]
        if total > sum_kiri:
            sum_kiri = total
            idx_kiri = i

    sum_kanan = float("-inf")
    total = 0
    idx_kanan = mid + 1
    for j in range(mid + 1, hi + 1):
        total += arr[j]
        if total > sum_kanan:
            sum_kanan = total
            idx_kanan = j

    return idx_kiri, idx_kanan, sum_kiri + sum_kanan


def max_subarray(arr, lo, hi, indent=0):
    prefix = "  " + "  " * indent
    print(f"{prefix}Panggil max_subarray(arr, lo={lo}, hi={hi})")

    if lo == hi:
        print(f"{prefix}-> Base case: return ({lo}, {hi}, {arr[lo]})")
        return lo, hi, arr[lo]

    mid = (lo + hi) // 2
    print(f"{prefix}  mid = {mid}, bagi: kiri=[{lo}..{mid}], kanan=[{mid+1}..{hi}]")

    ll, lh, ls = max_subarray(arr, lo, mid, indent + 1)
    rl, rh, rs = max_subarray(arr, mid + 1, hi, indent + 1)
    cl, ch, cs = max_lintas(arr, lo, mid, hi)

    print(
        f"{prefix}  Kiri=({ll},{lh},{ls}), Kanan=({rl},{rh},{rs}), Cross=({cl},{ch},{cs})"
    )

    if ls >= rs and ls >= cs:
        print(f"{prefix}-> return KIRI ({ll},{lh},{ls})")
        return ll, lh, ls
    elif rs >= ls and rs >= cs:
        print(f"{prefix}-> return KANAN ({rl},{rh},{rs})")
        return rl, rh, rs
    else:
        print(f"{prefix}-> return CROSS ({cl},{ch},{cs})")
        return cl, ch, cs


print(f"\n[2] Proses Divide and Conquer (Recursion Tree)")
lo_hasil, hi_hasil, jumlah_maks = max_subarray(keuntungan, 0, n - 1)

print(f"\n[3] Hasil Akhir")
print(f"  Indeks (0-based) : [{lo_hasil}, {hi_hasil}]")
print(f"  Indeks (1-based) : [{lo_hasil+1}, {hi_hasil+1}]")
print(f"  Sub-array        : {keuntungan[lo_hasil:hi_hasil+1]}")
print(f"  Jumlah maksimum  : {jumlah_maks}")

print(f"\n[4] Kompleksitas Algoritma")
print(f"  Recurrence: T(n) = 2T(n/2) + O(n)")
print(f"  Master Theorem Case 2: T(n) = O(n log n)")
print("=" * 60)
