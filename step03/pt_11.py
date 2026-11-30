days_late = int(input("How many days late is the book? "))

fee = days_late * 0.25

if fee > 5.00:
    fee = 5.00

print(f"Late fee: ${fee:.2f}")
