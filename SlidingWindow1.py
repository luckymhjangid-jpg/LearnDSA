# find the maximum sum in subarray of k = 2 
arr = [100,200,300,400]
low = 0 
n = len(arr)
high = 1
sum = 0

for i in range(low,high+1):
    sum = sum + arr[i]

while(high < n):
    res = max(res,sum)
    low +=1
    high +=1
    sum = sum - arr[low-1]
    if high == n:
        break
    sum = sum + arr[high]
    





print(sum)


