#fibonacci series

n=int(input("Enter value for n "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b


