A = int(input("Enter an integer A: "))

sum_even = 0
for i in range(2, A + 1, 2): 
    sum_even += i

print(f"Sum of even numbers from 1 to {A}: {sum_even}")