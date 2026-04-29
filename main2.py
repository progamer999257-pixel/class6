num1=int(input("Enter a number that is NOT a decimal or fraction: "))
num2=int(input("Enter another number that is NOT a decimal or fraction: "))
if num2%num1==0:
    print(f"{num2} is divisible by {num1}.")
else:
    print(f"{num2} is NOT divisible by {num1}.")