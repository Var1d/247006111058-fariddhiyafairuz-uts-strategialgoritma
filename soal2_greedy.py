# ============================================================
# UTS Strategi Algoritma - Soal 2: Greedy Resource Allocation
# Nama : Farid Dhiya Fairuz
# NIM  : 247006111058
# ============================================================

# Dataset dari NIM: 3 digit terakhir = 058
# a = 0, b = 5, c = 8
a, b, c = 0, 5, 8
m = 6 + b  # jumlah aplikasi = 11
kapasitas = 20 + a + b  # kapasitas CPU = 25

print("=" * 60)
print("  UTS Strategi Algoritma")
print("  Soal 2 - Greedy Resource Allocation")
print("=" * 60)
print(f"  Nama : Farid Dhiya Fairuz")
print(f"  NIM  : 247006111058")
print(f"  a={a}, b={b}, c={c} | Aplikasi: m={m}, Kapasitas CPU: {kapasitas}")
print("=" * 60)

# 1. Hitung CPU dan Profit setiap aplikasi
aplikasi = []
for i in range(1, m + 1):
    cpu = (i * a + c) % 10 + 1
    profit = (i * b + a * c) % 50 + 10
    rasio = profit / cpu
    aplikasi.append({"id": i, "cpu": cpu, "profit": profit, "rasio": rasio})

print("\n[1] Data Tiap Aplikasi")
print(f"  {'App':>4} | {'CPU':>5} | {'Profit':>7} | {'Rasio (P/CPU)':>14}")
print("  " + "-" * 40)
for app in aplikasi:
    print(
        f"  App {app['id']:>2} | {app['cpu']:>5} | {app['profit']:>7} | {app['rasio']:>14.4f}"
    )

# 2. Greedy: urutkan berdasarkan rasio profit/CPU tertinggi
aplikasi_sorted = sorted(aplikasi, key=lambda x: x["rasio"], reverse=True)

print("\n[2] Urutan Pemilihan (Greedy by Rasio Tertinggi)")
print(f"  {'App':>4} | {'CPU':>5} | {'Profit':>7} | {'Rasio':>8} | Status")
print("  " + "-" * 55)

sisa_cpu = kapasitas
total_profit = 0
dipilih = []

for app in aplikasi_sorted:
    if app["cpu"] <= sisa_cpu:
        status = (
            f"DIPILIH  (sisa CPU: {sisa_cpu} - {app['cpu']} = {sisa_cpu - app['cpu']})"
        )
        sisa_cpu -= app["cpu"]
        total_profit += app["profit"]
        dipilih.append(app)
    else:
        status = f"DILEWATI (butuh {app['cpu']}, sisa {sisa_cpu})"
    print(
        f"  App {app['id']:>2} | {app['cpu']:>5} | {app['profit']:>7} | {app['rasio']:>8.4f} | {status}"
    )

print(f"\n[3] Hasil Akhir")
print(f"  Aplikasi terpilih : {[a['id'] for a in dipilih]}")
print(f"  CPU terpakai      : {kapasitas - sisa_cpu} / {kapasitas}")
print(f"  Sisa CPU          : {sisa_cpu}")
print(f"  Total profit      : {total_profit}")

print(f"\n[4] Mengapa Greedy Dapat Digunakan?")
print("  Masalah ini memiliki greedy-choice property:")
print("  Memilih aplikasi dengan rasio profit/CPU tertinggi")
print("  secara lokal menghasilkan solusi global yang optimal")
print("  untuk kasus di mana item bersifat diskrit (0/1).")
print("  Kompleksitas: O(m log m) untuk pengurutan.")
print("=" * 60)
