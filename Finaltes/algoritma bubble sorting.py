# ------------------------------
# BUBBLE SORT DI PYTHON
# ------------------------------

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        # Looping untuk setiap elemen
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Menukar elemen jika urutannya salah
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# ------------------------------
# Contoh penggunaan
# ------------------------------
data = [64, 34, 25, 12, 22, 11, 90]

print("Array sebelum di-sort:", data)
bubble_sort(data)
print("Array setelah di-sort:", data)
