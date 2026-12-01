name = input("Enter the player's name: ")
points = int(input("Enter the player's points: "))

bar = ""
for i in range(points):
    bar += "*"

print(f"{name}: {bar}")
