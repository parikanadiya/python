Acc_created=False

while(True):
    print("1.create a back account")
    print("2.deposite amount")
    print("3.withdraw amount")
    print("4.diaplay current balance")

    choice=int(input("enter your choice"))

    if choice==1:
        name=input("enter your name")
        accno=int(input("enter account number"))
        balance=int(input("enter account balance"))

        Acc_created=True
        print("account created succesfully")

    elif choice==2:
        if(Acc_created==False):
            print("please create account first")
        else:
            deposite=int(input("enter you want to deposite"))
            balance=balance+deposite
            print("amout deposited ")

    elif choice==3:
        print("-------------------")
        if(Acc_created==False):

            print("please create account first")
        else:
            withdraw=int(input("enter you want to withdraw"))
            if(withdraw>balance):
                print("insufficient balance")
            else:    
             balance=balance-withdraw
             print("amout withdrawal ")

    elif choice==4:
        print("-----current balance-----")         
        print("current : ",balance)
    


        
