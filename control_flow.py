"""
age = int(input("Enter your age"))
if age >=7:
    print("you are eligible to sign up")
elif age >= 20:
    print("you are not eligible to sign up")

else:
    print("you are an underage")    


score = int(input("Enter your score"))

if score >= 80:
    print("excellent")
elif score >= 50:
    print("pass")
else:
    print("fail")
    


#CALCULATE

num = int(input("Enter your number: "))
if num % 2 == 0:
    print("even") 
else:
    print("odd")
    
    
    
password = input("Enter password: ")
if password == "password123":
    print("access granted")
else:
    print(("Wrong password...Acesss Denied"))
    """

"""    
password = input("Enter password: ")
if password == "password123":
    print("access granted")
elif password ==int("1234"):
    print("invalid format")
else:
    print(("Wrong password...Acesss Denied"))
    
"""

age = int(input("Enter your age: "))

if age >= 19:
    print("Adult")
elif age == 18:
    print("just became an Adult")
else:
    print("Minor")