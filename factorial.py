def factorial(number):
   if number==0 or number==1:
    return 1
   else:
     return number*factorial (number-1)
no=int(input("enter number"))
print("factorial is",factorial(no))