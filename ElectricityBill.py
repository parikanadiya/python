consumer_name = ""
units = 0
bill_amount = 0

while True:
    print("\n--- Electricity Bill Menu ---")
    print("1. Enter consumer name and units consumed")
    print("2. Calculate electricity bill")
    print("3. Display bill details")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        consumer_name = input("Enter consumer name: ")
        units = int(input("Enter units consumed: "))

    elif choice == "2":
        if consumer_name == "":
            print("Please enter consumer details first!")
        else:
            if units <= 100:
                bill_amount = units * 5
            elif units <= 200:
                bill_amount = (100 * 5) + (units - 100) * 7
            else:
                bill_amount = (100 * 5) + (100 * 7) + (units - 200) * 10
            print("Bill calculated successfully.")

    elif choice == "3":
        if consumer_name == "":
            print("No consumer details found!")
        else:
            print("\n--- Bill Details ---")
            print("Consumer Name :", consumer_name)
            print("Units Consumed:", units)
            print("Bill Amount   : ₹", bill_amount)

    elif choice == "4":
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")