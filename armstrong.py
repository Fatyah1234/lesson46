number=int(input("ebnter your number"))
n = len(str(number))
resultnumber=0
temp=number
while temp>0:
    digits=temp%10
    resultnumber+=digits**n
    temp//=10
if number==resultnumber:
    print("it is an armstrong number")
else:
    print("its not an armstrong number")