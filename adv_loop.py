"""

for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end="")
    print()
    
    
for i in range(4, -0, -1):
    for j in range(i, i+i):
      print(j, end="")
    print()
"""


correct_password = 12345
max_tries = 3

while max_tries > 0:
    password = int(input("Enter password: "))
    if password == correct_password:
        print("Access granted")
        break
    else:
        max_tries -=1
        print("Try again tries left", max_tries)
    if max_tries == 0:
        print("ACCESS DENI")
        
