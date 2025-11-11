age = int(input("Enter your age:"))
if age >= 100:
    print("You are too old to sign up")
if age >= 18:
    print("eligible for credit card")
elif age < 0: #else if check something else 
    print("Youre dumb")
else:
    print("grow up first 💔, needa be 18 gang")



response = str(input("Would you like some food? (Y/N)"))
if response == "Y": # "==" comparison tool
    print("have food")
else:
    print ("No food for you")

name = input("enter your name")
if name == "":
    print("you did not enter your name")
else:
    print(f"hello {name}")


for_sale = True 
if for_sale:
    print("This item is for sale")
else: 
    print("This item is not for sale")

online = False
if online:
    print("The user is online")
else:
    print("This user is offline")