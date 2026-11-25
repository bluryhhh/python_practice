import json
file_path = "/Users/pl/work/python/practice/pythonauthsysten/users.json"

try: 
 with open(file_path, "r") as file:
  users = json.load(file)
except FileNotFoundError: 
   print("file not found, creating a new database")
   users = {}
except json.JSONDecodeError:
 print("database is corrupted")
 users = {}
   
def signup():
    while True: 
     username = input("enter ur username: ").strip()
     if not username:
      print("username cant be empty")
     elif username in users:
        print("username alreay taken try a differennt one")
     else:  
       break

    while True:
     password = input("enter ur pass: ").strip()
     if not password:
        print("passwords cant be empty")
     else:
        break
     
    users[username] = {"username": username, "password": password}

    with open(file_path, "w") as file:
     json.dump(users, file, indent=4)
     print("user successfuly created")


def login():
    while True:
        currentuser = input("enter ur user: ").strip()
        if not currentuser:
            print("username cant be empty")
        elif currentuser in users:
            currentpass = input("enter ur password: ").strip()
            if not currentpass:
               print("password cant be empty")
            elif currentpass == users[currentuser]["password"]:
                changepass = input("would you like to change your password, enter yes or no: ")

                if changepass == "yes":
                    while True:
                        oldpass = input("enter ur old password: ").strip()
                        if oldpass == users[currentuser]["password"]:
                            break
                        print("password is incorrect or empty")

                    while True:
                        newpass = input("enter ur new password: ").strip()
                        if not newpass:
                            print("password is empty")
                        else:
                            break

                    users[currentuser]["password"] = newpass
                    

                print("successfuly logged in, would u like to enter an email aswell? (optional): ")
                decision = input("write yes or no: ")
                if decision == "yes":
                    email = input("enter ur email: ")
                    users[currentuser]["email"] = email
                    print("email successfuly added")
                elif decision == "no":
                    print("no problem, enjoy")

                with open(file_path, "w") as file:
                    json.dump(users, file, indent=4)
                break
            else:
                print("password is incorrect")
        else:
            print("user does not exist")

    
while True:
    print("1 for login")
    print("2 for signup")
    print("3 for exit")

    choice = input("")

    if choice == "1":
        login()

    elif choice == "2":
        signup()

    elif choice == "3":
        print("program ended")
        break

    else:
        print("false choice")