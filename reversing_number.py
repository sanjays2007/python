n=12345
reversed_num=0

while n > 0:
    d = n % 10 
    reversed_num = reversed_num * 10 + d
    n //= 10

print(reversed_num)