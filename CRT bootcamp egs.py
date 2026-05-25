# accept 9 dig number and find sum of 1st and last digit in 3 steps
n0 = int (input("Enter no: "))
n9 = n0%10
n1 = n0//100000000
n0 = n0//10
result9 = n9+n1
print(result9)