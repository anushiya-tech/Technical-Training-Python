numbers = [1, 2, 3, 4]

print(numbers[-2])
numbers = [1, 2, 3]

numbers.append(4)
print("After append:", numbers)

numbers.extend([5, 6])
print("After extend:", numbers)

x = (7)

print(type(x))

my_dict = {}

my_tuple = (1, 2)
my_dict[my_tuple] = "Python"

print(my_dict)

my_list = [1, 2]

my_dict[my_list] = "Python"