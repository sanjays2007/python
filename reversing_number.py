n=int(input("Enter a Number to be reversed : "))
reversed_num=0

while n > 0:
    d = n % 10
    reversed_num = reversed_num * 10 + d
    n = n // 10

print(reversed_num)