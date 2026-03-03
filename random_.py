import random as r

num1=r.randint(1,100) #1 to 100 random number generate
print(num1)

num2=r.random() #0 to 1 random number generate
print(num2)

num3=r.uniform(1,100) #1 to 100 random number generate with decimal
print(num3)

num4=r.choice("python") #randomly select a character from the string
pick=r.choice([1,2,3,4,5]) #randomly select a number from the list
print(num4)#randomly select a character from the string
print(pick)
pick1=r.choice((1,2,3,4)) #randomly select a number from the tuple
print(pick1)#randomly select a number from the range

num5=[1,2,3,4,5]
sample=r.sample(num5,3) #randomly select 3 numbers from the list
print(sample)#{[1,2,3,4,5],3}---> 3 numbers randomly selected from the list

num6=r.shuffle(num5) #randomly shuffle the list
print(num5)#[2,1,4,5,3]---> randomly shuffled

num7=r.randrange(1,100,2) #1 to 100 random odd number generate
print(num7)