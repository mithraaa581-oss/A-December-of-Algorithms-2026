s = input("Enter a string: ")

s = ''.join(ch.lower() for ch in s if ch.isalnum())

if s == s[::-1]:
    print("Valid Palindrome")
else:
    print("Not a Valid Palindrome")
