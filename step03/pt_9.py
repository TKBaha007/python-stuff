order_total = float(input("Enter the order total: $"))
gift_wrap = input("Would you like gift wrap? (y/n): ").lower()

final_total = order_total

if order_total < 50:
    final_total += 5.99

if gift_wrap == "y":
    final_total += 3.00

print(f"Final total: ${final_total:.2f}")