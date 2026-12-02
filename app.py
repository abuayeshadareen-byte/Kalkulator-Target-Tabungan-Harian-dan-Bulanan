import math

print("=" * 45)
print("   KALKULATOR TARGET TABUNGAN")
print("       HARIAN DAN BULANAN")
print("=" * 45)

# Input data
target = float(input("Masukkan target tabungan (Rp): "))
waktu = int(input("Masukkan lama menabung (bulan): "))
tabungan_awal = float(input("Masukkan tabungan saat ini (Rp): "))

# Proses perhitungan
if target <= 0 or waktu <= 0 or tabungan_awal < 0:
    print("\nData yang dimasukkan tidak valid!")

elif tabungan_awal >= target:
    print("\nTarget tabungan sudah tercapai!")

else:
    sisa_target = target - tabungan_awal

    tabungan_bulanan = sisa_target / waktu
    tabungan_harian = sisa_target / (waktu * 30)

    persentase = (tabungan_awal / target) * 100

    # Output hasil
    print("\n" + "=" * 45)
    print("          HASIL PERHITUNGAN")
    print("=" * 45)

    print(f"Target Tabungan    : Rp{target:,.0f}")
    print(f"Tabungan Saat Ini  : Rp{tabungan_awal:,.0f}")
    print(f"Sisa Target        : Rp{sisa_target:,.0f}")

    print("-" * 45)

    print(f"Tabungan Per Hari  : Rp{math.ceil(tabungan_harian):,.0f}")
    print(f"Tabungan Per Bulan : Rp{math.ceil(tabungan_bulanan):,.0f}")

    print(f"Persentase Tercapai: {persentase:.1f}%")

    print("=" * 45)
    print("Semangat menabung! Target pasti tercapai!")



