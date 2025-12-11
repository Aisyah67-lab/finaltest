# ------------------------------
# ARRAY DUA DIMENSI DI PYTHON
# ------------------------------

# Membuat array 2D (list of lists)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Menampilkan seluruh array 2D
print("Isi array 2D:")
for row in matrix:
    print(row)

# Mengakses elemen tertentu
print("Elemen baris 1, kolom 2:", matrix[0][1])  # indeks mulai dari 0

# Mengubah elemen tertentu
matrix[1][2] = 60
print("Array setelah mengubah elemen baris 2 kolom 3 menjadi 60:")
for row in matrix:
    print(row)

# Menambahkan baris baru
matrix.append([10, 11, 12])
print("Array setelah menambahkan baris baru:")
for row in matrix:
    print(row)

# Menambahkan kolom baru (misal kolom ke-4)
for i in range(len(matrix)):
    matrix[i].append((i+1)*10)
print("Array setelah menambahkan kolom baru:")
for row in matrix:
    print(row)
