# 1. Count and display vowels in a string

s = input("Enter a string: ")

vowels = "aeiou"
count = 0

print("Vowels present in the string:")

for i in s.lower():
    if i in vowels:
        count += 1
        print(i)

print("Total number of vowels:", count)


# 2. Check whether all characters are unique

s = input("Enter a string: ")

unique = set(s)

if len(unique) == len(s):
    print("All characters in the string are unique")
else:
    print("All characters in the string are not unique")