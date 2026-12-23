def divide(arr,l,r):
    if (l<r):
        p = partion(arr,l,r)
        divide(arr,l,p-1)
        divide(arr,p+1,r)

def partion(arr,l,r):
    pivot = arr[l]
    i = l+1
    j=r
    while True:
        while(i<=j and pivot >arr[i]):
            i+=1
        while(i<=j and pivot <arr[j]):
            j-=1

        if (i<j):
            arr[i],arr[j] = arr[j],arr[i]
        else:
            break
    arr[l],arr[j] = arr[j],arr[l]
    return j


n=int(input("Enter the size of array:"))
arr =[]
for i in range(n):
    arr.append(int(input("Enter the array elements:")))

divide(arr,0,len(arr)-1)
print(arr)