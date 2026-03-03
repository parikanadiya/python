s=input("enter a string : ")       #for both ch if onr lower second upper present or not

result=[]

for c in s:
    if c.lower() in s and c.upper() in s:  #if upper lower present
        if c.lower() not in result:         #then check if alreay present since if starting then no duplicate 
            result.append(c.lower())  #if not in so append in list in lower case 

print("result : ",result)           
