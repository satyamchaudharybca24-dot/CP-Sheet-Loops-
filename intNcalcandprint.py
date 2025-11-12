N = input("Enter an integer: ")  

digit_sum = 0
for char in N:
    if char.isdigit(): 
        digit_sum += int(char)

print(f"Sum of digits of {N}: {digit_sum}")