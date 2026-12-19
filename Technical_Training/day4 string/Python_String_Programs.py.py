
# 1. Remove vowels from Mysore
s="Mysore"
vowels="aeiouAEIOU"
res=""
for i in s:
    if i not in vowels:
        res+=i
print(res)

# 2. ASCII sum divisible by 4 and 5
s="P"
total=0
for i in s:
    ascii=ord(i)
    total+=ascii
if total%4==0 and total%5==0:
    print("yes")
else:
    print("NA")

# 3. Reverse Bangalore without built-in functions
st="Bangalore"
rev=""
for i in st:
    rev=i+rev
print(rev)

# 4. Check palindrome ignoring case
s="java"
s=s.lower()
rev=""
for i in s:
    rev=i+rev
if s==rev:
    print("palindrome")
else:
    print("not palindrome")

# 5. Count vowels and consonants
s="Technology"
vowels="aeiou"
count=0
for i in s:
    if i.lower() in vowels:
        count+=1
print("vowels:",count)
consonant=len(s)-count
print("consonants:",consonant)

# 6. First non-repeating character
s="developer"
for i in s:
    count=0
    for j in s:
        if i==j:
            count+=1
    if count==1:
        print("first non-repeating character:",i)
        break

# 7. Replace a with @
s="Karnataka"
res=""
for i in s:
    if i=="a":
        res+="@"
    else:
        res+=i
print(res)

# 8. Uppercase and reverse learning
s="learning"
u=s.upper()
rev=""
for i in u:
    rev=i+rev
print(rev)

# 9. Check anagrams
s1="listen"
s2="silent"
if len(s1)!=len(s2):
    print("Not Anagrams")
else:
    for i in s1:
        count1=0
        count2=0
        for j in s1:
            if i==j:
                count1+=1
        for j in s2:
            if i==j:
                count2+=1
        if count1!=count2:
            print("Not Anagrams")
            break
    else:
        print("Anagrams")

# 10. Extract digits and find their sum
s="abc123xyz456"
digits="0123456789"
total=0
for i in s:
    if i in digits:
        total+=int(i)
print(total)

# 11. Most frequent character with smallest lexicographical tie
s="management"
max_count=0
result=""
for i in s:
    count=0
    for j in s:
        if i==j:
            count+=1
    if count>max_count:
        max_count=count
        result=i
    elif count==max_count and i<result:
        result=i
print("Most frequent character:",result)
print("Frequency:",max_count)

# 12. Remove duplicate characters
s="Mississippi"
d=[]
for i in s:
    if i not in d:
        d.append(i)
print("After removing duplicates:","".join(d))

# 13. Check whether all characters are unique
s="Programming"
for i in s:
    count=0
    for j in s:
        if i==j:
            count+=1
    if count>1:
        print("All characters are not unique")
        break
else:
    print("All characters are unique")

# 14. Extract numbers and find their sum
s="hello123world456"
digits="0123456789"
num=""
total=0
for i in s:
    if i in digits:
        num+=i
    elif num!="":
        total+=int(num)
        num=""
if num!="":
    total+=int(num)
print("Sum:",total)

# 15. Reverse words in a sentence
s="Hello World from Java"
words=s.split()
rev=""
for i in words:
    rev=i+" "+rev
print(rev.strip())

# 16. Longest substring without repeating characters
s="abcabcbb"
max_len=0
for i in range(len(s)):
    l=""
    for j in range(i,len(s)):
        if s[j] in l:
            break
        l+=s[j]
    if len(l)>max_len:
        max_len=len(l)
print("Longest length:",max_len)

# 17. Check alphanumeric
s="abcd1234"
if s.isalnum():
    print("Alphanumeric")
else:
    print("Not Alphanumeric")

# 18. Replace spaces with underscores
s="open ai chat"
s=s.replace(" ","_")
print(s)

# 19. Count occurrence of each character
s="statistics"
l=[]
for i in s:
    if i not in l:
        count=0
        for j in s:
            if i==j:
                count+=1
        l.append(i)
        print(i,"=",count)

# 20. Toggle case
def toggle(s):
    res=""
    for i in s:
        if i.islower():
            res+=i.upper()
        else:
            res+=i.lower()
    return res
s="AbCdeF"
print(toggle(s))

# 21. Smallest and largest substring of length 3
s="welcometojava"
l=[]
for i in range(len(s)-2):
    l.append(s[i:i+3])
small=l[0]
large=l[0]
for i in l:
    if i<small:
        small=i
    if i>large:
        large=i
print("Smallest:",small)
print("Largest:",large)

# 22. Starts with vowel and ends with consonant
s="Abcdef"
vowels="aeiouAEIOU"
if s[0] in vowels and s[-1].isalpha() and s[-1] not in vowels:
    print("Yes")
else:
    print("No")

# 23. Separate letters and numbers
s="level12345"
letters=""
numbers=""
for i in s:
    if i.isalpha():
        letters+=i
    elif i.isdigit():
        numbers+=i
print("Letters:",letters)
print("Numbers:",numbers)

# 24. Print all substrings
s="abc"
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        print(s[i:j])

# 25. Shift characters by 2 ASCII positions
s="HelloWorld"
res=""
for i in s:
    res+=chr(ord(i)+2)
print(res)

# 26. Reverse odd-index strings and add
input_list=["12345","67890","45678","13579"]
output_list=[]
for i in range(0,len(input_list),2):
    a=input_list[i]
    b=input_list[i+1][::-1]
    c=str(int(a)+int(b))
    output_list.append(c[:5])
print(output_list)

# 27. Multiply even-index strings and reverse odd-index strings
input_list=["123","456","789","321"]
output_list=[]
for i in range(0,len(input_list),2):
    a=str(int(input_list[i])*2)
    b=input_list[i+1][::-1]
    c=a+b
    output_list.append(c[-6:])
print(output_list)

# 28. Create a string chain
arr=["hello","world","code","java"]
result=[arr[0]]
for i in range(1,len(arr)):
    prev=result[-1]
    curr=arr[i]
    if prev[-1].lower() in "aeiou":
        curr+=str(len(prev))
    elif prev[-1].isalpha():
        curr=str(len(curr))+curr
    elif prev[-1].isdigit():
        curr=curr[::-1]
    result.append(curr)
print(result)

# 29. Daily temperatures
temperatures=[73,74,75,71,69,72,76,73]
result=[]
for i in range(len(temperatures)):
    count=0
    for j in range(i+1,len(temperatures)):
        if temperatures[j]>temperatures[i]:
            count=j-i
            break
    result.append(count)
print(result)

# 30. Append or prepend length
input_list=["123","4567","890","12345"]
output_list=[]
for i in range(len(input_list)):
    s=input_list[i]
    if i%2==0:
        s=s+str(len(s))
    else:
        s=str(len(s))+s
    output_list.append(s[:5])
print(output_list)

# 31. Replace characters at given indices
s="hello"
indices=[1,3]
replacement="*"
l=list(s)
for i in indices:
    l[i]=replacement
result="".join(l)
print(result)

# 32. Interleave two lists
arr1=["a","b","c"]
arr2=["1","2","3","4"]
result=[]
for i in range(max(len(arr1),len(arr2))):
    if i<len(arr1):
        result.append(arr1[i])
    if i<len(arr2):
        result.append(arr2[i])
print(result)
