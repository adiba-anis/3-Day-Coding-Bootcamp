# Find max of 5 number
n1 = int(input)
n2 = int(input)
n3 = int(input)
n4 = int(input)
n5 = int(input)
max = n1
if max < n2:
   max = n2
if max < n3:
   max = n3
if max < n4:
    max = n4
if max < n5:
    max = n5
print("the maximum number is: ", max)

#Check if a year is a leap year or not
year = int(input("enter year: "))
if year%100!=0: #century leap year
    if year%4==0: #normal leap year
        print("It is a leap year")
    else:
        print("Not a leap year")
else:
    if year%400==0:
        print("It's a leap year")
    else:
        print("Not a leap year")
