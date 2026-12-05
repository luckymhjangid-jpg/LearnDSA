arr = [1,2,4,4]
sum = 0 
low = 0 
high = 0 
target = 4 
result = []
while (high < len(arr)):
    sum = sum + arr[high]
    while (sum >=target):
        res_size = (high -low) +1
        result.append(res_size)
        sum = sum - arr[low]
        low +=1
    high +=1

print(min(result))
