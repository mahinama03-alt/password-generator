
import secrets
import string

print(" -------- PASSWORD GENERATOR --------")
length=int(input("enter the length of password:"))

uppercase =string.ascii_uppercase
lowercase =string.ascii_lowercase
number =string.digits
symbols =string.punctuation

character= uppercase+lowercase+number+symbols

password=""

if length<=0:
    print("enter a positive value")
else:

    for i in range(length):
        password=password+secrets.choice(character)

    print('your password is',password)
input("press enter to exit!!")