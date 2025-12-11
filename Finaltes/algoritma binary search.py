# ------------------------------
# BINARY SEARCH DI PYTHON
# ------------------------------

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2  # mencari indeks tengah
        if arr[mid] == target:
            return mid  # elemen ditemukan, kembalikan indeks
        elif arr[mid] < target:
            low = mid + 1  # cari di sisi kanan
        else:
            high = mid - 1  # cari di sisi kiri
    return -1  # elemen tidak ditemukan

# ------------------------------
# Contoh penggunaan
# ------------------------------
data = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72]  # array harus terurut
target = 23

hasil = binary_search(data, target)

if hasil != -1:
    print(f"Elemen {target} ditemukan pada indeks {hasil}.")
else:
    print(f"Elemen {target} tidak ditemukan di array.")
