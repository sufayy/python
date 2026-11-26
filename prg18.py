numbers=list(map(int,input("Enter integer:").split()))
result=[]
for n in numbers:
 if n%2 !=0:
   result.append(n)
print(result)
