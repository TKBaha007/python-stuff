rating = int(input("Enter a rating from 1 to 5: "))

if rating < 1 or rating > 5:
    print("Error: rating must be 1 to 5.")
else:
    print(f"Thanks for the rating of {rating}!")