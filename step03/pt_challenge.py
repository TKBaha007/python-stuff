# Pool Pass Receipt Calculator
# Calculates pass pricing with optional weekend and towel add-ons.

# Constants
CHILD_PRICE = 4.00
STUDENT_PRICE = 6.00
ADULT_PRICE = 9.00
WEEKEND_CHARGE = 2.00
TOWEL_PRICE = 1.50

# Input
name = input("Enter your name: ")
age = int(input("Enter your age: "))
day = input("Enter the day of the week: ").lower()
towel = input("Rent a towel? (y/n): ").lower()

# Processing & Output
if age < 5 or age > 100:
    print("Error: age must be 5 to 100.")
else:
    if age < 13:
        pass_type = "Child"
        base_price = CHILD_PRICE
    elif age <= 18:
        pass_type = "Student"
        base_price = STUDENT_PRICE
    else:
        pass_type = "Adult"
        base_price = ADULT_PRICE

    total = base_price

    print(f"Receipt for {name}")
    print(f"{pass_type} Pass: ${base_price:.2f}")

    if day == "saturday" or day == "sunday":
        total += WEEKEND_CHARGE
        print(f"Weekend: ${WEEKEND_CHARGE:.2f}")

    if towel == "y":
        total += TOWEL_PRICE
        print(f"Towel: ${TOWEL_PRICE:.2f}")

    print(f"Total: ${total:.2f}")