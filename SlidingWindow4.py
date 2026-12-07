# find the longest substring without duplicate elements 

qString = "abbacd"
low = 0
high = 0
reString = []
hashmap = {}

while(high < len(qString)):
    
    item = qString[high]

    if item in hashmap:
        hashmap[item] +=1
    else:
        hashmap[item] = 1

    k = (high - low) + 1
    while len(hashmap) < k:
        
        lowitem = qString[low]
        hashmap[lowitem] -=1
        if hashmap[lowitem] == 0:
            del hashmap[lowitem]
        low +=1
        k -=1

    if len(hashmap) == k:
        res =qString[low:high+1]
        reString.append(res)

    high +=1


print(max(reString ,key=len))
