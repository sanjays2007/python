#python program to simulate atm withdrawl with the following
# balance=10000
# conditions:
# -amount must be positive
# -amount must not exceed the available balance
# -otherwise display successfull withdrawl.
# display available balance

balance = 10000

amount = float(input("Enter withdrawal amount: "))

if amount <= 0:
    print("Amount must be positive.")
elif amount > balance:
    print("Insufficient balance. Amount exceeds available balance.")
else:
    balance -= amount
    print("Successful withdrawal.")

print("Available balance:", balance)