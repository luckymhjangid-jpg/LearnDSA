# # longest substring with  exactly k distinct characters 


queString = "aabaaab"
reString =[]
target = 2
low = 0
high = 0
item =queString[0]
hasmap = {}
while high < len(queString):
    item = queString[high]
    if item in hasmap:
        hasmap[item] +=1
    else:
        hasmap[item] =1

    while(len(hasmap) > target):
        itemlow = queString[low]
        hasmap[itemlow] -=1
        if hasmap[itemlow] == 0:
            del hasmap[itemlow]
        low +=1

    if len(hasmap) == target:
        res = queString[low:high+1]
        reString.append(res)
    high +=1

print(max(reString,key=len))








        
    
