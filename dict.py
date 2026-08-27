#wap to find frequency of each number from a list
l1=[12,34,67,12,34,67,1,34,67,89,90,87,65,34]
freq={}
for i in l1:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1

print(freq)


#for key,value in freq.items():
    #print(f"{key} occurs {value} times")