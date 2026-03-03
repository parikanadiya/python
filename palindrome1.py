num=int(input("enter any number : "))
original=num
rev=0

while(original>0):
   digit=original%10   #get last digit
   rev=rev*10+digit
   original=original//10  #remove last digit

print("reverse number is :",rev)

if(num==rev):
 print("palindrone number")
else:
 print("not palindrome")
