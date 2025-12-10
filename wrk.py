def reverse_string(s):
    """Return the reverse of the input string s."""
    return s[::-1]



def is_palindrome(s):
    """Check if the input string s is a palindrome."""
    return s == s[::-1]


def gcd(a, b):
    """Calculate the greatest common divisor of a and b using Euclid's algorithm."""
    while b:
        a, b = b, a % b
    return a



def lcm(a, b):
    """Calculate the least common multiple of a and b."""
    return abs(a * b) // gcd(a, b)

def find_ascii():
    char = input("Enter a character: ")
    
    if len(char) == 1:
        print(f"ASCII value of '{char}' is {ord(char)}")
    else:
        print("Error: Please enter only one character.")



# def smart_function():
#     text = input("Enter anything: ")
    
#     print("\nChoose an operation:")
#     print("1. Length")
#     print("2. Reverse")
#     print("3. Convert to ASCII")
#     print("4. Convert to uppercase")

#     choice = input("Enter choice (1-4): ")

#     if choice == "1":
#         print("Length =", len(text))
#     elif choice == "2":
#         print("Reversed =", text[::-1])
#     elif choice == "3":
#         for c in text:
#             print(f"{c} -> {ord(c)}")
#     elif choice == "4":
#         print("Uppercase =", text.upper())
#     else:
#         print("Invalid choice.")

# smart_function()


# find_ascii()

