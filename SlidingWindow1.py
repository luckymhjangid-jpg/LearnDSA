# find the maximum sum in subarray of k = 2 
arr = [100,200,300,400]
low = 0 
n = len(arr)
high = low+1
sum = arr[low] + arr[high]
maxx = 0
while high <n:

    maximum = max(maxx,sum)
    if arr[high] ==arr[n-1]:
        break
    low +=1
    high +=1
    sum = sum - arr[low-1] + arr[high]



print(sum)


