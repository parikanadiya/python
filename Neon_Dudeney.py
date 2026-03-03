n=int(input("rnter a number : "))
#-----------------Neon number-----------------------
square=n*n       #num:9  9*9=81   8+1=9 = neon 
stemp=n
sdigit=0

while(stemp>0):
    snum=stemp%10
    sdigit=sdigit+snum
    stemp=stemp//10

if snum==n:
    print("neon number")
else:
    print("not neon number")       

#-----------Dudeney------------

dtemp=n
ddigit=0          #512  5+1+2=8   8*8*8=512    root of 512 =8  so 8=8

while Dtemp>0:
    Dnum=Dtemp%10   #512%10=2 / 51%10=1 /5%10=5
    Ddigit=Ddigit+Dnum  #2  + 1 + 5=8
    Dtemp=Dtemp//10  #512//10=51   51//10=5   5//10=0

root=round(n**(1/3)) # 512**(1/3) = 8

if root*root*root==n and Ddigit==root:  #8*8*8==512  and 8==8
    print("Dudeney number")
else:
    print("not Dudeney number")    
