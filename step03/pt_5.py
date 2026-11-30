age = int(input("Enter your age: "))
has_permit = input("Do you have a permit? (y/n): ").lower()

if age >= 15 and has_permit == "y":
    print("You can drive with an adult.")
else:
    print("You cannot drive with an adult.")