num = int(input("enter your number here: "))

if num >0:
    print("postive")
elif num < 0 :
    print("negative")
else:
    print("zero")



#scolraship ok#

mark = int(input("enter your mark here :  "))
attendence  = int(input("enter your attendece: "))

if mark > 85:
    if attendence > 90:
        print("scolarship approved")
    else:
        print("no scholarship appproved") 
else:
    print("failed")



#login system


login = input("Enter your username: ")
pAss = input("Enter your password: ")

if login == "username":
    if pAss == "python123":
        print("login successfull")
    else:
        print("invalid password")
else:
    print("invalid username")

    if pAss !="python123":
        print("invalid password")




#students eligility
mark = int(input(" enter your mark here: "))
attendence = int(input("enter your attecne here: "))

if mark >=35:
    if attendence >=75:
        print("eligible to pass")
    else:
        print("attendence shortage")
else:
    print("failed in exam")

    if not attendence >=75:
        print("attednce are insufficent")



marks = 85
if marks >=90:
    print("excellent")
elif marks >=70:
    print("good")
elif marks>=50:
    print("pass")
else:
    print("fail")



number  = 15
if number >=20:
    print("high")
elif number>=10:
    print("medium")                     
else:
    print("low")



number = -12
if number >=1:
     print("postive")
elif number <0:
    print("negetive")
else:
    print("zero")

     






