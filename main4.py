# take 3 inputs from the user regarding the speed of the cyclist. Find the averege and compare which cyclist is slower than the average speed.
first=int(input("Enter a number for the first cyclist's speed."))
second=int(input("Enter a number for the second cyclist's speed."))
third=int(input("Enter a number for the third cyclist's speed."))
average=(first+second+third)/3
print(f"The avrage speed of all three cyclists is {average}")
if average>first and average>second and average>third:
    print(f"{average} is greater than {first}, {second}, {third}.")
elif average>first and average>second:
    print(f"{average} is greater than {first}, {second}.")
elif average>second and average>third:
    print(f"{average} is greater than {third}, {second}.")
elif average>first and average>third:
    print(f"{average} is greater than {first}, {third}.")
elif average>first:
    print(f"{average} is greater than {first}.")
elif average>second:
    print(f"{average} is greater than {second}.")
elif average>third:
    print(f"{average} is greater than {third}.")
else:
    print("Invalid input.")