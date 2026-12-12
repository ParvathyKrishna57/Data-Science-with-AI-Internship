x=[1,3,6,'a',1.5]
print(type(x))
print(x)
print([3])
print(x)
print(x[-3])
print(x[1:5])
print(x[1:5:2])
x.append(10)
print(x)
x.insert(4,12)
print(x)
del(x[3])
print(x)
print(len(x))
if 10 in x:
    print("Yes")
else:
    print("No")
for i in range(len(x)):
    print(x[i])

