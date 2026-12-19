# 1. Import string module
import string

# 2. Find the length of a string
s="hello everyone,iam anu "
count=0
for i in s:
    count+=1
print(count)

# 3. Convert a string into uppercase
print(s.upper())

# 4. Convert a string into lowercase
print(s.lower())

# 5. Reverse a string
print(s[::-1])

# 6. Count the number of vowels in a string
vowels="aeiou"
count=0
for i in s:
    if i in vowels:
        count+=1
print(count)

# 7. Count the number of consonants in a string
count=0
for i in s:
    if i.isalpha() and i not in vowels:
        count+=1
print(count)

# 8. Check whether a string is a palindrome
rev=s[::-1]
if rev==s:
    print("palindrome")
else:
    print("not palindrome")

# 9. Remove punctuation from a string
for char in s:
    if char in string.punctuation:
        s=s.replace(char," ")
print(s)

# 10. Count the number of words in a string
split=s.split()
count=0
for i in split:
    count+=1
print(count)

# 11. Replace 'e' with 'o' in a string
print(s.replace("e","o"))

# 12. Count the occurrence of each character in a string
l=[]
for i in s:
    if i not in l:
        count=0
        for j in s:
            if i==j:
                count+=1
        l.append(i)
        print(i,"=",count)