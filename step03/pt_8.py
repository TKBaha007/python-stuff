num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

if num1 > num2:
    print(f"{num1} is bigger.")
elif num2 > num1:
    print(f"{num2} is bigger.")
else:
    print("They are equal.")