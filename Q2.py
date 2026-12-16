# python program to get a student mark and calculate their grade using nested if
# condition:
#     if mark below 50 display fail
#     if mark is 90 print grade a 
#     if mark is 75 print grade b
#     else c

# Student Grade Calculation using Nested If

mark = int(input("Enter student mark: "))

if mark < 50:
    print("Fail")
else:
    if mark >= 90:
        print("Grade A")
    else:
        if mark >= 75:
            print("Grade B")
        else:
            print("Grade C")