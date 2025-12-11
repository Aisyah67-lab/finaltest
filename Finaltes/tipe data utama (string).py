# ------------------------------
# TIPE DATA STRING DI PYTHON
# ------------------------------

# Membuat variabel string
nama = "Rofii Agustiawann"
jurusan = "Informatika"

# Menampilkan string
print("Nama:", nama)
print("Jurusan:", jurusan)

# Menggabungkan string (concatenation)
salam = "Halo, " + nama + "!"
print(salam)

# Mengulang string
echo = "Python! " * 3
print(echo)

# Mengakses karakter dalam string
print("Karakter pertama nama:", nama[0])
print("Karakter terakhir nama:", nama[-1])

# Memotong string (slicing)
print("3 karakter pertama nama:", nama[:3])
print("Karakter dari indeks 5 sampai 10:", nama[5:11])

# Mengubah huruf besar/kecil
print("Huruf besar:", nama.upper())
print("Huruf kecil:", nama.lower())

# Mengecek panjang string
print("Panjang nama:", len(nama))
