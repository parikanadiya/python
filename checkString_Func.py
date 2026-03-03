string=input("Enter a string: ")

if(string.isdigit()):
    print("string is numeric")
elif(string.isalpha()):
    print("string is alphabetic")
elif(string.isalnum()):
    print("string is numeric and alphabetic") 

else:
    print("string contails special character")           