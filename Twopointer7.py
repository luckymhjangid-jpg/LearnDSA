# DNF (Dutch National Flag problem)
arr = [2,0,2,1,1,0]
low = 0 
mid = 0
n = len(arr)
high = n - 1 

while(mid <= high):
    if arr[mid] == 0:
        temp = arr[low]
        arr[low] = arr[mid]
        arr[mid] = temp

        mid +=1
        low +=1

    elif arr[mid] == 1:
        mid +=1

    else: 
        
        temp = arr[mid]
        arr[mid] = arr[high]
        arr[high] = temp

        high -=1

print(arr)