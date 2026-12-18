n = int(input("Enter number of terms: "))
print("Fibonacci Series:")
a = 0
b = 1
for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c