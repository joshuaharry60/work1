"""

import random
secreat = random.randint(100,200)
def guess_game():
    while True:
        guess = int(input("Enter a number from (1-10): "))
        if guess == secreat:
            print("You won!!!👏👏🎉🎉🎉")
            break
        elif guess < secreat:
            print("guess too low")
        else:
            print("guess too high")
guess_game()           
"""
"""
def greet(name):
    print("hello"+" " + name)
    
greet("Harry")
greet("Samuel")
greet("Adamu")
greet("Emeka")
"""
"""
def add(a,b):
    return a*b
result =(5*10)
print(result)
"""



school = 15

def greet():
    print(school)
greet()


def hello():
    x = 12
    print(x)
hello()


        