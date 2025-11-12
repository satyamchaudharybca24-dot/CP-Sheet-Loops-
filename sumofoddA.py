A = int(input("Enter an integer A: "))

sum_odd = 0
for i in range(1, A + 1, 2): 
    sum_odd += i

print(f"Sum of odd numbers from 1 to {A}: {sum_odd}")