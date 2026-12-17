def Quicksort(arr,l,r):
    if(l<r):
        p = partition(arr,l,r)

        Quicksort(arr,l,p-1)
        Quicksort(arr,p+1,r)


def partition(arr,l,r):
    pivot = arr[l]
    i = l+1
    j = r

    while True:
        while(i<=j and arr[i] < pivot):
            i +=1

        while(i<=j and arr[j] > pivot):
            j -=1


        if i < j:
            temp = arr[i]
            arr[i] = arr[j]
            arr[j] = temp

        else:
            break

    arr[l],arr[j] = arr[j] , arr[l]
    return j 


