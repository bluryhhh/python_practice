
import json

file_path = "/Users/pl/work/python/practice/pythonauthsysten/users.json"

try:
 with open(file_path, "r") as file:
    tempsave = json.load(file)
except FileNotFoundError:
  print("file doesnt exist")

try:
 with open(file_path, "r") as file:
    users = json.load(file)
except FileNotFoundError: 
  print("file doesnt exist")
except json.JSONDecodeError: 
  print("file is corrupted, creating the new file")
  users = {}

def signup():

  while True:
   print("signup page")
   print("enter ur username:")
   username = input(" ").strip()
   if not username: 
     print("username cant be emppty")
   elif username in users:
     print("username already taken, try a new one")
   else: break


  while True: 
   print("enter ur password") 
   password = input("").strip()
   if not password: 
    print("password cant be empty") 
   else: break
  
  users[username] = {"username": username, "password": password}
  with open (file_path, "w") as file:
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
     print("welcome back",  username)
     print("enter ur password")

     while True: 
      password = input("").strip()
      if not password:
       print("password is empty")
      elif password != users[username]["password"]:
        print("wrong password")
      else:
        break

      print("would u like to change ur password?. answer with yes or no")
      decision = input()

      while True:
       if decision == "yes":
        oldpass = input("enter ur old passoword")
       if oldpass == users[username]["password"]:
          newpass = input("enter ur new password")
          users[username]["password"] = newpass

          with open(file_path, "w") as file:
           json.dump(users, file, indent=4)

          print("successfully password changed")
          break
       
       else: 
         print("wrong password") 
      print("would u like the undo all the changes?")

      if choice == "yes":
       with open(file_path, "w") as file:
        json.dump(tempsave, file, indent=4)

      else: 
       print("no problemo")

   else: 
     print("username does not exist")
    
  

  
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