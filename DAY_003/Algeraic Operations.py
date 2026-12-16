a=int(input("Enter a number"))
b=int(input("Enter second no."))
s=a+b
d=a-b
p=a*b
q=a/b
r=a%b
print("1.Sum")
print("2.Difference")
print("3.Product")
print("4.Quotient")
print("5.Reminder")
c=int(input("Enter the choice"))
if c==1:
    print("Sum=",s)
elif c==2:
    print("Difference=",d)
elif c==3:
    print("Product=",p)
elif c==4:
    print("Quotient=",q)
elif c==5:
    print("Reminder=",r)
else:
    print("Invalid Choice")
