a=input("Enter a number:")
try:
    int(a)
    print("integer vlaue")
except:
   try:
     float(a)
     print("floating value")
   except:
       try:
        complex(a)
        print("complex value")
       except:
             print("invalid")
