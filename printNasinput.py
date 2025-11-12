N = int(input("Enter a positive integer N: "))

print("Natural numbers from", N, "to 1 are:", end=' ')
for i in range(N, 0, -1):
    print(i, end=' ')