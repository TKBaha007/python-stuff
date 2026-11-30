rating = int(input("Rate your teacher (1-5): "))
while rating <1 or rating > 5:
    print("please enter 1 to 5.")
    rating = imt(input("Rate your teacher (1-5): "))
    
print(f"thanks for the {rating}!")