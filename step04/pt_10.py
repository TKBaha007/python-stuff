total = 0

for i in range(5):
    score = float(input(f"Enter test score #{i + 1}: "))
    total += score

average = total / 5
print(f"Average score: {average:.1f}")