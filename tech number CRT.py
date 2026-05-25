no = int (input("enter any number:"))
count = 0
save = no
while no>0:
    no = no//10
    count = count+1
no=save
if count%2==0:
    mid = count//2
    n1= no%10**mid
    n2 = no//10**mid
    sum = n1+n2
    if sum*sum == no:
        print("number is tech number")
    else:
        print("can't find tech number")