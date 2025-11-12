A = int(input("Enter base (A): "))
B = int(input("Enter exponent (B): "))

if B == 0:
    result = 1 
elif B < 0:
    positive_result = 1
    for _ in range(abs(B)):
        positive_result *= A
    result = 1 / positive_result
else:
    result = 1
    for _ in range(B):
        result *= A

print(f"{A}^{B} = {result}")