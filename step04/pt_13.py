count = 0
number = int(input("Enter a number (0 to stop): "))

while number != 0:
    if number > 0:
        print("Positive")
    else:
        print("Negative")
    count += 1
    number = int(input("Enter a number (0 to stop): "))

print("All done")
print(f"Numbers entered: {count}")