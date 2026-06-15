"""
correct_password = "main12345"
max_attempt = 3
user_try = 1 #count from 1
password = input("Enter your password: ") 
while password != correct_password and user_try < max_attempt:
    user_try += 1
    password = input(f"Try again: ")
if password == correct_password:
        print("access granted")
else:
    print("you reached you max try get loss")


item_list = [
    "book", "pen", "pencil", "eraser", "notebook"
]

for i in item_list:
    print(i , "*", 1 * 5)
    
    
play_list = ["song1", "song2", "song3", "song4", "song5"]
for song in play_list:
    print(song, "*", 1 )
    
for i in range (1,5):
    for j in range(2,5):
        print(i,j)\
"""

def greet():
    name = input("Enter your name: ")
    print(f"Hello, {name}! Welcome to the program.")
    
def good():
    jess = input("Enter about jesse: ")
    print(jess)    
    
if __name__ == "__main__":
    greet()
    good()
