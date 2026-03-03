num=int(input("enter limit :"))
a=0
b=1
print("print till limit : ",num)

while(a<=num):
    print(a,end=" ")
    c=a+b
    a=b
    b=c