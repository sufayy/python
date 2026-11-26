n=int(input("Enter no.of terms N:"))
a,b=0,1
print("fibonacci seies:",end="")
for i in range(n):
 print(a,end="")
 a,b=b,a+b 
