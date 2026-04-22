def is_palindrome(s):
    return s == s[::-1]

text = input("Enter a string: ")
if is_palindrome(text):
    print(text, "is a Palindrome")
else:
    print(text, "is not a Palindrome")