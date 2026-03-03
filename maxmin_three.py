a=int(input("enter first(a) number "))
b=int(input("enter seconf(b) number "))
c=int(input("enter third(c) number "))

max=a
min=a

if(b>max):
    max=b
    print(" b is max")
if(b<min):
    min=b
    print("b is min")

if(c>max):
    max=c
    print("c is max")
if(c<min):
    min=c
    print("c is min")        
