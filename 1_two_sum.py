list = [2,11,15,7]
target= 9
new_list = []

for i in range(len(list)):
    for j in range(i+1,len(list)):
        if list[i] + list[j] == target:
            new_list.append(i)
            new_list.append(j)
        
print(new_list)
        


     
        
