#Reverse of a number
no = int(input("Enter number : "))
rev =0
while no>0:
    rem = no%10
    rev = rev*10+rem
    no = no//10
print("Reverse: ", rev)

#Count digits
no = int(input("enter no: "))
no = 0
count = 0
while no>0:
    no = no//10
    count == count+1

print("Count: ",count)

#sum of all digits(123: 1+2+3)
no = int (input("Enter number: "))
sum =0
while no>0:
    rem = no%10
    sum = no*10+rem
    no = no//10
print("Sum: ", sum)

no = int(input("Enter number: "))
fact = 1
while no>0:
    fact = fact*no
    no = no-1
print("Factorial is: ",fact)


