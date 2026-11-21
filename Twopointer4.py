number1 = [1,4,7] 
number2 = [3,7,9]
i=0
j=0
k=0
srtJionarry = []
n = len(number1)
m = len(number2)
while(i< n and j < m):
    if number1[i] < number2[j]:
        srtJionarry.append(number1[i])
        i += 1
        
    else:
        srtJionarry.append(number2[j])
        j +=1
        

while(i<n):
    srtJionarry.append(number1[i])
    i += 1

while(j<m):
    srtJionarry.append(number2[j])
    j += 1

print(srtJionarry)
