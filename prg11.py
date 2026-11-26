names=input("Enter first names seperated by space:").split()
count=0
for name in names:
  count+=name.lower().count('a')
  print("Number of occurances of 'a':",count)
