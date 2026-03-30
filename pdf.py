import random

# Generate a list of numbers from 1 to 322
numbers = list(range(1, 323))

# Shuffle the list to get random order
random.shuffle(numbers)

# Print all the numbers
for number in numbers:
    print(number)
