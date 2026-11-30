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