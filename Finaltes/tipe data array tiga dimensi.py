# ------------------------------
# ARRAY TIGA DIMENSI DI PYTHON
# ------------------------------

# Membuat array 3D (list of lists of lists)
cube = [
    [  # Layer 1
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ],
    [  # Layer 2
        [10, 11, 12],
        [13, 14, 15],
        [16, 17, 18]
    ],
    [  # Layer 3
        [19, 20, 21],
        [22, 23, 24],
        [25, 26, 27]
    ]
]

# Menampilkan seluruh array 3D
print("Isi array 3D:")
for layer in cube:
    for row in layer:
        print(row)
    print("--- Layer selesai ---")

# Mengakses elemen tertentu (misal layer 2, baris 1, kolom 3)
print("Elemen di layer 2, baris 1, kolom 3:", cube[1][0][2])

# Mengubah elemen tertentu
cube[0][2][1] = 88
print("Array setelah mengubah elemen layer 1, baris 3, kolom 2 menjadi 88:")
for layer in cube:
    for row in layer:
        print(row)
    print("--- Layer selesai ---")
