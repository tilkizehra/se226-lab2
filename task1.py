
#task1
number = int(input("Please enter a positive integer greater than 1: "))

steps = 0

print(number, end="")


while number != 1:
    if number % 2 == 0:

        number = number // 2
    else:

        number = number * 3 + 1

    print(f" -> {number}", end="")
    steps += 1

print(f"\nTotal steps: {steps}")

