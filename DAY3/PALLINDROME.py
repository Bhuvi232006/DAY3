S = input("enter a number: ")
reverse = S[::-1]

if S == reverse:
    print("palindrome")
else:
    print("not a palindrome")