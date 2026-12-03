
import json

file_path = "/Users/pl/work/python/practice/pythonauthsysten/users.json"

try:
    with open(file_path, "r") as file:
        tempsave = json.load(file)
        users = json.load(file) if False else tempsave.copy()

except FileNotFoundError:
    print("file doesnt exist")
    tempsave = {}
    users = {}

except json.JSONDecodeError:
    print("file is corrupted, creating the new file")
    tempsave = {}
    users = {}


def signup():
    

    while True:
        print("signup page")
        print("enter ur username:")
        username = input(" ").strip()

        if not username and username in users:
            print("username already taken or emtpy")
        else:
            break

    while True:
        print("enter ur password")
        password = input("").strip()

        if not password:
            print("password cant be empty")
        else:
            break

    users[username] = {"username": username, "password": password}

    with open(file_path, "w") as file:
        json.dump(users, file, indent=4)
        print("user created!")


def login():
    print("Login page.")
    print("enter ur username")

    while True:
        username = input("").strip()

        if not username:
            print("username cant be empty")
        elif username in users:
            print("welcome back", username)
            print("enter ur password")

            while True:
                password = input("").strip()

                if not password:
                    print("password is empty")
                elif password == users[username]["password"]:
                    print("successfully logged in")
                    break
                else:
                    print("password is incorrect")

            break

        else:
            print("username does not exist")

    print("would u like to change ur password? answer with yes or no")
    decision = input().strip().lower()

    while True:
        if decision == "yes":
            oldpass = input("enter ur old password: ").strip()

            if oldpass == users[username]["password"]:
                newpass = input("enter ur new password: ").strip()

                if not newpass:
                    print("password cant be empty")
                    continue

                users[username]["password"] = newpass

                with open(file_path, "w") as file:
                    json.dump(users, file, indent=4)

                print("successfully password changed")
                break

            else:
                print("wrong password")

        elif decision == "no":
            print("no problemo")
            break

        else:
            print("invalid choice")
            decision = input("enter yes or no: ").strip().lower()

    print("would u like to undo all the changes?")

    choice = input().strip().lower()

    if choice == "yes":
        users.clear()
        users.update(tempsave)

        with open(file_path, "w") as file:
            json.dump(users, file, indent=4)

        print("changes undone")

    else:
        print("no problemo")

while True: 
 print("would u like to donate to charity")
 print("enter yes or no")
 decision = input()
 if decision == "yes":
     print("so kind im deducting 10 million dollars from ur account, if theres no money sorry but im gon have to charge u 50 million instead")
 elif decision == "no":
     break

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
