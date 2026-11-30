SECRET = "python"

guess = input("Guess the secret word: ").lower()

if guess == SECRET:
    print("bingo!")
else:
    print("wrong guess.")
    