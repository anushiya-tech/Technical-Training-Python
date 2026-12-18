number=list(map(int,input("Enter the numbers:").split(',')))
largest=float('-inf')
second_largest=float('-inf')
for num in number:
    if num>largest:
        second_largest=largest
        largest=num
    elif num>second_largest and num!=largest:
        second_largest=num
print("Second largest number is:",second_largest)