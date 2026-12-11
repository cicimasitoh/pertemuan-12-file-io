
def baca_data():
    data_nilai = []

    try:
        with open("data/nilai.txt", "r") as file:
            for baris in file:
                baris = baris.strip()

                if baris == "":
                    continue

                try:
                    nim, nilai = baris.split(",")
                    nilai = float(nilai)
                    data_nilai.append((nim, nilai))

                except ValueError:
                    print(f"Baris tidak valid dan dilewati: {baris}")

    except FileNotFoundError:
        print("File nilai.txt tidak ditemukan.")

    return data_nilai


def tulis_rekap(data_nilai):
    if len(data_nilai) == 0:
        print("Tidak ada data nilai yang dapat direkap.")
        return

    daftar_nilai = [nilai for nim, nilai in data_nilai]

    jumlah_data = len(daftar_nilai)
    rata_rata = sum(daftar_nilai) / jumlah_data
    nilai_tertinggi = max(daftar_nilai)
    nilai_terendah = min(daftar_nilai)
    jumlah_lulus = sum(1 for nilai in daftar_nilai if nilai >= 60)

    hasil = (
        "HASIL REKAP NILAI\n"
        "=================\n"
        f"Jumlah mahasiswa: {jumlah_data}\n"
        f"Rata-rata nilai: {rata_rata:.2f}\n"
        f"Nilai tertinggi: {nilai_tertinggi}\n"
        f"Nilai terendah: {nilai_terendah}\n"
        f"Jumlah mahasiswa lulus: {jumlah_lulus}\n"
    )

    print(hasil)

    with open("data/hasil_rekap.txt", "w") as file:
        file.write(hasil)

    print("Hasil rekap berhasil disimpan ke hasil_rekap.txt.")


data = baca_data()
tulis_rekap(data)
