# ------------------------------
# SELECTION SORT DI PYTHON
# ------------------------------

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        # Anggap elemen i sebagai elemen terkecil
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        # Tukar elemen terkecil dengan elemen di posisi i
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

# ------------------------------
# Contoh penggunaan
# ------------------------------
data = [64, 25, 12, 22, 11]

print("Array sebelum di-sort:", data)
selection_sort(data)
print("Array setelah di-sort:", data)
