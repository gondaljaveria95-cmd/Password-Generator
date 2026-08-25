import string
import random

'''string.ascii_letters
string.digits
string.punctuation'''


'''print(string.ascii_letters)
print(string.digits)
print(string.punctuation)'''

characters= string.digits + string.ascii_letters + string.punctuation
'''print(characters)'''

# jb mjhe specific krna ho k itne chahracters ka password dena hai>>>>length=8
# when i need k user khud select kre us ko ktne characters ka password chahiye
length=int(input("Enter Password Length:"))
password=""

for i in range(length):
   password += random.choice(characters)


print("Generated Password:",password)
print(random.choice(string.ascii_lowercase))
print(random.choice(string.ascii_uppercase))