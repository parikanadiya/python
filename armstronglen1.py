num=int(input("enter any number : "))  #armstrong : 370
                                       #	 3*3+7*3+0*3=370
temp=num
count=len(str(num))
sum=0

while(temp>0):

  digit=temp%10
  sum=sum+(digit**count)
  temp=temp//10

if sum==num:
  print("armstrong number ")
else:
  print("not armstrong number ")
