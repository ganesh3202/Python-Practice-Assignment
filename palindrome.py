value = input("Enter a string or number: ")

if value == value[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")