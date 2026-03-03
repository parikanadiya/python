saved_user = ""
saved_pass = ""

while True:
    print("\n1. Set Username & Password")
    print("2. Login")
    print("3. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        saved_user = input("Set username: ")
        saved_pass = input("Set password: ")
        print("Credentials saved!")

    elif ch == 2:
        u = input("Enter username: ")
        p = input("Enter password: ")

        if u == saved_user and p == saved_pass:
            print("Login Successful ✅")
        else:
            print("Login Failed ❌")

    elif ch == 3:
        break

    else:
        print("Invalid choice")