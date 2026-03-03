num=int(input("enter any number : "))
largest=0
digit=0
smallest=9

temp=num

while(temp>0):
 digit=temp%10

 if(digit>largest):
  largest=digit

 if(digit<smallest):
  smallest=digit

 temp=temp//10

print("large :",largest)
print("small :",smallest)

