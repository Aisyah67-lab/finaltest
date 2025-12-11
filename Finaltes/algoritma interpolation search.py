# ------------------------------
# INTERPOLATION SEARCH DI PYTHON
# ------------------------------

def interpolation_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high and target >= arr[low] and target <= arr[high]:
        # Menghindari pembagian dengan nol
        if arr[high] == arr[low]:
            if arr[low] == target:
                return low
            else:
                return -1
        
        # Rumus posisi perkiraan
        pos = low + ((high - low) * (target - arr[low])) // (arr[high] - arr[low])
        
        if arr[pos] == target:
            return pos  # elemen ditemukan
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1

    return -1  # elemen tidak ditemukan

# ------------------------------
# Contoh penggunaan
# ------------------------------
data = [10, 20, 30, 40, 50, 60, 70, 80, 90]  # array harus terurut
target = 50

hasil = interpolation_search(data, target)

if hasil != -1:
    print(f"Elemen {target} ditemukan pada indeks {hasil}.")
else:
    print(f"Elemen {target} tidak ditemukan di array.")
