import random
a = [random.randint(0,10) for i in range(0,10)]
#b = [i for i in range(0,100) if i % a == 0]
b = [random.randint(0,10) for i in range(0,10)]
d = []
for i in a:
    for j in b:
        if i == j:
            if i not in d:
                d.append(i)

print(a)
print(b)
print(d)