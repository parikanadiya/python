num=int(input("enter any number : "))
temp=num
count=0

while(temp>0):
  count=count+1
  temp=temp//10

temp=num
sum=0
while(temp>0):

  digit=temp%10
  sum=sum+(digit**count)
  temp=temp//10

if sum==num:
  print("armstrong number ")
else:
  print("not armstrong number ")

