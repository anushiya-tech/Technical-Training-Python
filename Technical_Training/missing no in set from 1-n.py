s=set(map(int,input("Enter numbers:").split()))
n=int(input("Enter number to check:"))
for i in range(1,n+1):
    if i not in s:
        print("missing number in set from 1-n:",i)
