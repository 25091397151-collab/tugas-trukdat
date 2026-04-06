def bubble_sort(data):
    n = len(data)
    arr = data.copy()
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
        print(f"Iterasi {i+1}: {arr}")
    return arr

def selection_sort(data):
    arr = data.copy()
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        print(f"Iterasi {i+1}: {arr}")
    return arr

def insertion_sort(data):
    arr = data.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        while j >= 0 and key < arr[j]:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
        print(f"Iterasi {i}: {arr}")
    return arr

# Main Program
n = int(input("Masukkan jumlah data: "))
data = []
for i in range(n):
    data.append(int(input(f"Data ke-{i+1}: ")))

print("\n--- BUBBLE SORT ---")
bubble_sort(data)

print("\n--- SELECTION SORT ---")
selection_sort(data)

print("\n--- INSERTION SORT ---")
insertion_sort(data)
