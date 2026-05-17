import random

list=[]
n=100
for i in range(n):
    list.append(i+1)


random.shuffle(list)
list=list[::3]

list.sort()
print(list)

