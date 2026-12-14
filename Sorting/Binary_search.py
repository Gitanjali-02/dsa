
arr = [1, 2, 3, 4, 5, 6]
key = 5

low = 0
high = len(arr) - 1

while low <= high:
    mid = (low + high) // 2

    if key == arr[mid]:
        print("Found")
        break
    elif key < arr[mid]:
        high = mid - 1
    else:
        low = mid + 1
else:
    print("Not Found")
