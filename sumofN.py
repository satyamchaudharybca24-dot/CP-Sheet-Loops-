N = int(input("Enter a positive integer N: "))

sum_natural = 0
for i in range(1, N + 1):
    sum_natural += i

print(f"Sum of natural numbers from 1 to {N} is: {sum_natural}")