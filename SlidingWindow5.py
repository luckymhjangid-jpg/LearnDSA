arr = "abcadab"
k = 2
hash_arr = [0]*26
low = 0 
high = 0 
resarr = []

while(high < len(arr)):
    ch_high = arr[high]
    index_high = ord(ch_high) - ord('a')
    hash_arr[index_high] +=1
    maxxcount = max(hash_arr)
    hash_len = (high - low) +1
    diff = hash_len - maxxcount
    while(diff > k):
        ch_low = arr[low]
        index_low = ord(ch_low) - ord('a')
        hash_arr[index_low] -=1
        maxxcount = max(hash_arr)
        hash_len = (high - low) +1
        diff = hash_len - maxxcount
        low +=1
        if low >= len(arr):
            break

    resarr.append(arr[low:high+1])

    high +=1
print(hash_arr)

print(resarr)
