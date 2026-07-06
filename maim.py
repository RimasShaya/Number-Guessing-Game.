import random
# Set the range of numbers
min_num = 1
max_num = 100
# Generate a random secret number
secret_number = random.randint(min_num, max_num)
print("Welcome to the Number Guessing Game!")
print(f"Guess a number between {min_num} and {max_num}")
# Counter for number of attempts
attempts = 0
# Loop until the correct guess
while True:
# Get user input
guess = int(input("Enter your guess: "))
attempts += 1
# Check if the guess is too high
if guess > secret_number:
print("Too High")
# Check if the guess is too low
elif guess < secret_number:
print("Too Low")
# Correct guess
else:
print("Correct!")
print(f"You guessed it in {attempts} attempts.")
break
