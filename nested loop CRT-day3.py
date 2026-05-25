for x in range(1,10001):
    no =  x
    save = no
    sum = 0
    fact = 1
    while no>0:
        rem = no%10
        fact=1
        while rem > 0:
            fact = fact*rem
            rem = rem-1
            sum = sum+fact
    if sum == save:
        print("Peterson number ",fact ,x)


