total_produksi = 0

for hari in range(1, 8):
    print(f"--- Hari ke-{hari} ---")
    nama = input("Nama kandang : ")
    ayam = int(input("Jumlah ayam  : "))
    telur = int(input("Jumlah telur : "))
    
    rata = telur / ayam
    total_produksi += telur
    
    if rata >= 0.8:
        kat = "Produktif Tinggi"
    elif 0.5 <= rata <= 0.79:
        kat = "Produktif Sedang"
    else:
        kat = "Produktif Rendah"
    
    print(f"Laporan: {nama} - Rata-rata: {rata:.2f} ({kat})")

print(f"\nTotal produksi selama 7 hari: {total_produksi} telur.")