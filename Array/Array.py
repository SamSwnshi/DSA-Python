import array

val = array.array('i',[2,3,4,5,6,7])

# print(val)
for i in range(0,6):
    print(val[i],end=' ')

for i in range(len(val)):
    print(val[i])

for x in val:
    print(x, end=' ')