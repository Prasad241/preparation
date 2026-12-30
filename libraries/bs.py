 
arr=[8, 9, 12, 23, 27]
target=8
low=0
high=len(arr)-1


while low <= high:
    mid = (low + high) // 2

    if target == arr[mid]:
        print(f"Element Found at {mid0}")
        break
    elif target < arr[mid]:
        high = mid - 1

    elif target > arr[mid]:
        low = mid + 1

