# ------------------------------
# INSERTION SORT DI PYTHON
# ------------------------------

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]  # elemen yang akan disisipkan
        j = i - 1
        # Geser elemen yang lebih besar dari key ke kanan
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        # Sisipkan elemen key ke posisi yang tepat
        arr[j + 1] = key

# ------------------------------
# Contoh penggunaan
# ------------------------------
data = [12, 11, 13, 5, 6]

print("Array sebelum di-sort:", data)
insertion_sort(data)
print("Array setelah di-sort:", data)
