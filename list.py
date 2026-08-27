#wap create a list having all odd no between 200 to 500
l=[]
for i in range(200,501):
    if i%2!=0:
        l.append(i)
print(l)