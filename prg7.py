a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
c=int(input("Enter the third number:"))
if a>=b and a>=c:
 biggest=a
elif b>=a and b>=c:
 biggest=b
else:
 biggest=c
print("the biggest number is:",biggest)
