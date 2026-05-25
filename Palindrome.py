# find palindrome number from 1 to ten thousand
for x in range (1,10001):
    no = x
    rev =0
    while no>0:
         rem = no%10
         rev = rev*10+rem
         no = no//10
    
    if x==rev :
        print("Palindrome ", x)