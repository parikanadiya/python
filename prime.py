num=int(input("enter any number : "))
if num<=1:
    print(" not prime ")
else:
    i=2
    is_prime=True
    while(i<num):
        if(num%i==0):
            is_prime=False
            break
        i=i+1

    if is_prime:
        print("prime")
    else:
        print("not prime")    

