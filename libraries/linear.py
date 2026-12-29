arr=[10, 20, 30, 40, 50]
search=int(input("Enter Element to Search:"))

found=False

for i in range (len(arr)):
    if arr[i] == search:
        
        print(f"Element found at {i} position")
        found=True
        break;

if found == False:
    print(f" Element {search} not found in the array!")
