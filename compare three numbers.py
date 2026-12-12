a=int(input("Enter a first number:"))
b=int(input("Enter a second number:"))
c=int(input("Enter a third number:"))
if(a>b and a>c):
    print("A is greater")
elif(b>a and b>c):
    print("B is greater")
elif(c>a and c>b):
    print("C is greater")
else:
    print("All are equal")