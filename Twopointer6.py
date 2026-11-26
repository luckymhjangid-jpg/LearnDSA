# triplet smaller sum than target
def countTriplets(arr: list[int] , target:int) ->int:
    arr.sort()
    ans = 0
    n = len(arr)
    for i in range(n-2):
        left = i +1
        right =n-1
        while(left < right):
            sum = arr[i] + arr[left] + arr[right]

            if sum < target:
                ans = ans + (right - left)
                left += 1
            else:
                right -= 1
    return ans

arr = [5,1,3,4,7]
target = 12

print(countTriplets(arr,target))
            
        
