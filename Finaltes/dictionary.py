# ------------------------------
# DICTIONARY DI PYTHON
# ------------------------------

# Membuat dictionary
data_mahasiswa = {
    "NIM": "12345",
    "Nama": "Rofii Agustiawann",
    "Jurusan": "Informatika",
    "Umur": 20
}

# Menampilkan seluruh dictionary
print("Data Mahasiswa:", data_mahasiswa)

# Mengakses nilai berdasarkan key
print("Nama Mahasiswa:", data_mahasiswa["Nama"])
print("NIM Mahasiswa:", data_mahasiswa["NIM"])

# Menambahkan item baru
data_mahasiswa["Semester"] = 4
print("Setelah menambahkan Semester:", data_mahasiswa)

# Mengubah nilai item
data_mahasiswa["Umur"] = 21
print("Setelah mengubah Umur:", data_mahasiswa)

# Menghapus item
del data_mahasiswa["Jurusan"]
print("Setelah menghapus Jurusan:", data_mahasiswa)

# Menampilkan semua key
print("Key dalam dictionary:", list(data_mahasiswa.keys()))

# Menampilkan semua value
print("Value dalam dictionary:", list(data_mahasiswa.values()))

# Menampilkan semua item (key-value)
print("Items dalam dictionary:", list(data_mahasiswa.items()))
