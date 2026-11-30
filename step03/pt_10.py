is_member = input("Are you a club member? (y/n): ").lower()

if is_member == "y":
    grade = int(input("What grade are you in? "))
    if grade == 12:
        price = 3
    else:
        price = 5
else:
    price = 8

print(f"Your ticket price is ${price}.")
