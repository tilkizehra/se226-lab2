
fizz_count = 0
buzz_count = 0
fizzbuzz_count = 0

n = int(input("Please enter a number between 10 and 100: "))
while n < 10 or n > 100:
    n = int(input("Invalid input. Please enter a number between 10 and 100: "))


for i in range(1, n + 1):

    if i % 7 == 0:
        print(f"({i} is skipped)")
        continue

    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
        fizzbuzz_count += 1
    elif i % 3 == 0:
        print("Fizz")
        fizz_count += 1
    elif i % 5 == 0:
        print("Buzz")
        buzz_count += 1
    else:
        print(i)

print("--- Summary ---")
print(f"Fizz count : {fizz_count}")
print(f"Buzz count : {buzz_count}")
print(f"FizzBuzz count: {fizzbuzz_count}")