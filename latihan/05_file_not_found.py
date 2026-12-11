
try:
    with open("data/file_tidak_ada.txt", "r") as file:
        isi = file.read()
        print(isi)

except FileNotFoundError:
    print("Error: File tidak ditemukan.")
