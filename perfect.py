num=int(input("enter any number : "))  # 6 perfect number because 6%1=0 6%2=0 6%3=0 the 1+2+3 also 6
sum=0

for i in range(1,num):
     if num%i==0:
        sum=sum+i

if sum==num:
  print("perfect number")
else:
  print("not perfect number")
