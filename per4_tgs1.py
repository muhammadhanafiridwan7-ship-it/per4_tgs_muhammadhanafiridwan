print("- Perhitungan Durasi Proyek -")

# Input jumlah hari
X = int(input("Masukkan jumlah hari: "))

# Perhitungan
Tahun = X // 365
SisaHari = X % 365

Bulan = SisaHari // 30
Hari = SisaHari % 30

# Output hasil
print("\nHasil konversi:")
print("Tahun :", Tahun)
print("Bulan :", Bulan)
print("Hari  :", Hari)