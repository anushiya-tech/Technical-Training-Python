text = "Anushiya"
count = 0
for a in text:
    count += 1
print("Length of string:", count)



numbers = list(map(int, input("Enter numbers: ").split()))
total = 0
for num in numbers:
    total = total + num
print("Sum:", total)



numbers = list(map(int, input("Enter numbers: ").split(',')))
total = 1
for num in numbers:
    total = total * num
print("Product:", total)


numbers = list(map(int, input("Enter numbers: ").split(',')))
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
print("Largest number:", largest)