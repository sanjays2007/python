#find target number in a list,using break

numbers = [11,34,24,65,30]
target =int(input("Enter number to search "))

for i in numbers:
    if i == target:
        print("Number Found")
        break
else:
    print("Number Not Found")
        

# if target in numbers:
#     print("Number is Found")

# else:
#     print("Number not Found")