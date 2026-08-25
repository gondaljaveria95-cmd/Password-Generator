import string
import random

characters= string.digits + string.ascii_letters + string.punctuation


try:
    length = int(input("Enter password length:"))


    password = ""
  
# user wants uppercase ,lowercase, digit and punctuation in password:

    if length < 4 :
        print ("password length must be of 4")
    else:

       password += random.choice(string.ascii_lowercase)
       password += random.choice(string.ascii_uppercase)
       password += random.choice(string.digits)
       password += random.choice(string.punctuation)
       remaining = length - 4

       print(password)
       print(remaining)


       for i in range(remaining):
          password += random.choice(characters)
       
       password = list(password)
       random.shuffle(password)
       password = ''.join(password)
       
       print("Generated Password:",password)

except:
    print("please enter number")