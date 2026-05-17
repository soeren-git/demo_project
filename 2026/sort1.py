import random

list=[]
n=100
for i in range(10):
    list.append(i+1)

print(list)



numbers=(1,1000)
for i in range(n):
    x=random.choice(numbers)
    list=list.append(x)