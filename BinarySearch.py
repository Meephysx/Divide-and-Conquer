def binary_search(arr, low, high, target):

    if high >= low:
        mid = (low + high) // 2 

        if arr[mid] == target:
            return mid  
        elif arr[mid] > target:
            return binary_search(arr, low, mid - 1, target)
        else:
            return binary_search(arr, mid + 1, high, target)
    else:
        return -1

data_sorted = [3, 9, 10, 27, 38, 43, 82]
target = 27

print("\nData:", data_sorted)
result = binary_search(data_sorted, 0, len(data_sorted) - 1, target)

if result != -1:
    print(f"Elemen {target} ditemukan pada indeks ke-{result}")
else:
    print(f"Elemen {target} tidak ditemukan")

target2 = 999
result2 = binary_search(data_sorted, 0, len(data_sorted) - 1, target2)
if result2 != -1:
    print(f"Elemen {target2} ditemukan pada indeks ke-{result2}")
else:
    print(f"Elemen {target2} tidak ditemukan")
