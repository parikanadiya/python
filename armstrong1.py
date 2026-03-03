number = int(input("Enter a number : "))
count = 0
copy = number
sum = 0

#count the digits
while(number!=0):
    number = number // 10
    count += 1
print(count)

number = copy

#power each digit with its count
while(number!=0):
    rem = number % 10
    sum += rem**count #rem*rem*rem*rem-
    number = number // 10

print(copy,end="->")
print(sum)


# number == orignial_number 