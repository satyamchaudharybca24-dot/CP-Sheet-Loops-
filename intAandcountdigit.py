N = input("Enter an integer: ") 

digit_count = 0
for char in N:
    if char.isdigit(): 
        digit_count += 1

print(f"Number of digits: {digit_count}")