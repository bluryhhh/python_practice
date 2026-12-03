def signup():
    username = input("Username: ")
    if not checkuser(username):
        print("Invalid username")
        return

    password = input("Password: ")

    if not checkpass(password):
        print("Invalid password")
        return

    print("Account created!")

def checkpass(password):
     return len(password) >= 8
    
def checkuser(username):
    return len(username) >= 5
signup()

while True: 
 print("would u like to donate to charity")
 print("enter yes or no")
 decision = input().lower()
 
 if decision == "no":
     print("womp womp")
 elif decision == "yes":
     print("so kind im deducting 10 million dollars from ur account")
     break
 else: 
     print("not an option buddy")