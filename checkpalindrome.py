A = input("Enter an integer: ") 
is_palindrome = True
length = len(A)
for i in range(length // 2):  
    if A[i] != A[length - 1 - i]:
        is_palindrome = False
        break
    
print(f"{A} is {'a palindrome' if is_palindrome else 'not a palindrome'}")