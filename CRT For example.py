sp=1
for x in range(4,0,-1): #rows
    for x in range(sp):
        print(" ",end="")
    for y in range(1,x+1): #coloumns
        print("*", end="")
    sp=sp+1
    print()
    