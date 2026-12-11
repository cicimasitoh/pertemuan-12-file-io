
with open("data/nilai.txt", "r") as file:
    for baris in file:
        nim, nilai = baris.strip().split(",")

        try:
            nilai = float(nilai)
            print(f"NIM: {nim}, Nilai: {nilai}")
        except ValueError:
            print(f"Data tidak valid: {baris.strip()}")
