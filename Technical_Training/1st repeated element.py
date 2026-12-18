s=set(map(int,input("Enter numbers:").split()))
unique=set(s)
duplicate=[]
for i in s:
    if i not in unique:
        duplicate.add(i)
print("1st repeated element in set:",duplicate[0])