n=int(input("enter a number : "))
a=n
length=len(str(n))
res=0

while n > 0:

    d = n % 10
    res = res + ( d ** length)
    n = n // 10

if  a == res :
    print("It is armstrong number")

else:
    print("It is not a armstrong number")