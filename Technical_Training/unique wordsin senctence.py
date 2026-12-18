# sentence=str(input("Enter a sentence:"))
# word=sentence.split()
# set=set()
# for i in word:
#     set.add(i)
# print("unique words in sentence:",set)



# import string

# sentence = input("Enter a sentence: ")

# for i in string.punctuation:
#     sentence = sentence.replace(i, ' ')

# words = sentence.split()

# unique_words = set(words)

# print("Unique words:", unique_words)



s = list(map(int, input("Enter numbers: ").split()))
unique = set()
duplicate = []

for i in s:
    if i in unique:
        duplicate.append(i)
    else:
        unique.add(i)

if duplicate:
    print("1st repeated element:", duplicate[0])
else:
    print("No repeated elements")