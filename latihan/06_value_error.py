
try:
    angka = int(input("Masukkan angka: "))
    print("Angka yang kamu masukkan:", angka)

except ValueError:
    print("Error: Kamu harus memasukkan angka, bukan huruf.")
