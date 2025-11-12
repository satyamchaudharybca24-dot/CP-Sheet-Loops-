A = int(input("Enter a number: "))

print(f"Multiplication table of {A}:")
for i in range(1, 11):  # Loop from 1 to 10
    print(f"{A} × {i} = {A * i}")