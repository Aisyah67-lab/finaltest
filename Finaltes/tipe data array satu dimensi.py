# ------------------------------
# ARRAY SATU DIMENSI DI PYTHON
# ------------------------------

# Membuat array (menggunakan list)
angka = [10, 20, 30, 40, 50]

# Menampilkan seluruh array
print("Isi array:", angka)

# Mengakses elemen array
print("Elemen pertama:", angka[0])
print("Elemen terakhir:", angka[-1])

# Menambahkan elemen ke array
angka.append(60)
print("Array setelah ditambahkan elemen 60:", angka)

# Mengubah elemen array
angka[2] = 35
print("Array setelah mengubah elemen ketiga menjadi 35:", angka)

# Menghapus elemen array
angka.remove(40)
print("Array setelah menghapus elemen 40:", angka)

# Menampilkan panjang array
print("Panjang array:", len(angka))
