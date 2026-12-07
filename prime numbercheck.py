num=int(input("enter your number"))
if num<=1:
    print("not prime")
else:
    for i in range(2,num):
        if num%i==0:
            print(num , "is  not Prime no")
            break
    else: 
            print(num , "is  Prime no")
           