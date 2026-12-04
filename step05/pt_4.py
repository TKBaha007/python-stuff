def average_of_three(a, b, c):
    return (a + b + c) / 3


score1 = float(input("Score 1: "))
score2 = float(input("Score 2: "))
score3 = float(input("Score 3: "))

average = average_of_three(score1, score2, score3)
print(f"Average: {average:.1f}")
