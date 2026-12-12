#find the minimun substring whose sum is greater than target
arr = [30,40,20 ,70,50,33]
anslist = []
target = 90
low = 0 
high = 0 
sumarr = 0 

while(high<len(arr)):
    sumarr = sumarr + arr[high]
    while(sumarr >target):

        ans = (high - low)+1
        anslist.append(ans)
        sumarr -=arr[low]
        low +=1
        
    high +=1

print(min(anslist))