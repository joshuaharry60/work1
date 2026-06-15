#Custom modules
def get_sysinfo():
    import os
    os.system("ipconfig")

def do_math():
    number1 = int(input("Enter a number to cal"))
    number2 = int(input("Enter a number to cal"))
    sum = number1+number2
    print(sum)
    
def get_host():
    import socket
    hostname = "google.com"
    ppp = socket.gethostbyname(hostname)
    print(ppp)
get_host()

def mkdir():
    





    


    
    