costPrice = int(input("Enter cost price: "))

student = str (input("are you a student? (y/n)"))
if student == "y":
    if costPrice > 500:
        ds = costPrice*0.1
    else:
        ds = costPrice*0.05
else:
    if costPrice > 500:
        ds = costPrice*0.08
    else:
        ds = costPrice*0.02

print ("Cost price: ",costPrice)
print ("Discount: ",ds)
print ("Gross price: ",costPrice-ds)