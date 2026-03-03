string = input("Enter string: ")

is_alpha = False
is_digit = False
is_special = False

i = 0
while i < len(string):
    ch = string[i]

    # Alphabet check using 'and'
    if ('a' <= ch and ch <= 'z') or ('A' <= ch and ch <= 'Z'): #- explicitly checks if ch lies between 'a' and 'z'.

        is_alpha = True
    # Digit check using 'and'
    elif ('0' <= ch and ch <= '9'):
        is_digit = True
    else:
        is_special = True

    i += 1

# Final classification
if is_alpha and not is_digit and not is_special:
    print("String is alphabetic")
elif is_digit and not is_alpha and not is_special:
    print("String is numeric")
elif is_alpha and is_digit and not is_special:
    print("String is alphanumeric")
else:
    print("String has special character")