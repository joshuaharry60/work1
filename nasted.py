"""
for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end="")
        print()
   
 
 
for i in range(1, 4):
     for x in range(2, i+1):
         print(x, end="")
         print()
         
         
         
for i in range(4, -0, -1):
    for x in range(i, i+1):
        print(x, end="")
        print()
            
            
        
for x in range(1, 21, 2):
    if x == 17:
        continue
    else:
        print(x)


name = input("Enter your name :")
if name == "":
    print("You did not ener your name :")
else:
    print(f"Hello Mr {name} you are welcome!")
   
   
name = input("Enter your name:")
if name == "":
    print("You did not enter your name:")
elif name == "Okon":
    print("Your tribe is calabar:")
elif name == "Tunde":
    print("Your tribe is Yoruba:")
elif name == "Adamu":
    print("Your tribe is Hausa:")
elif name == "Emeka":
    print("Your tribe is Igbo:")
else:
    print(f"You are welcome, glad to have you here!")
    
    


name = input("Enter your name:")
while name == "":
    print("You did not enter your name:")
    name = input("Enter your name:")
else:
    print(f"Hello welcome Mr {name}")
    

correct_password = "harry12345"
max_tries = 3
while max_tries > 0:
    password = input(("Enter password:"))
    if password == correct_password:
        print("Access granted")
        break
else:
    max_tries -=1
    print("Try again tries left, max_tries")
if max_tries == 0:
    print("max_tries reach ,You are blocked!!!")

    


correct_password = "123456"
max_tries = 3
while max_tries > 0:
    password = input("Enter password")
    if password == correct_password:  
        print("Access granted")
        break
   """
