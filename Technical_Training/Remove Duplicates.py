num=list(map(int,input("Enter numbers:").split(',')))
unique=[]
for i in num:
    if i not in unique:
        unique.append(i)
print(unique)

l=list(map(int,input("Enter numbers:").split(',')))
s=set()
for i in l:
    s.add(i)
print(s)


s=set(input("Enter set:").split(','))

print(s)