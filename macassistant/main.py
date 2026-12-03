
import subprocess
import webbrowser
import platform
import json
from datetime import datetime
from urllib.parse import quote

apps = {
    "calculator": {
        "windows": "calc.exe",
        "darwin": "Calculator"
    },
    "calc": {
        "windows": "calc.exe",
        "darwin": "Calculator"
    },
    "safari": {
        "windows": None,
        "darwin": "Safari"
    },
    "spotify": {
        "windows": "spotify",
        "darwin": "Spotify"
    },
    "chrome": {
        "windows": "chrome",
        "darwin": "Google Chrome"
    },
    "notes": {
        "windows": "notepad.exe",
        "darwin": "Notes"
    },
    "finder": {
        "windows": None,
        "darwin": "Finder"
    },
    "vscode": {
        "windows": "code",
        "darwin": "Visual Studio Code"
    }
}


def open_app(app_name):
    system = platform.system().lower()
    app = apps.get(app_name)

    if app:
        app = app.get(system)

        if app:
            try:
                if system == "windows":
                    subprocess.Popen(app, shell=True)
                else:
                    subprocess.run(["open", "-a", app], check=True)

                print(f"REN: Opening {app_name}...")

            except (subprocess.CalledProcessError, OSError):
                print(f"REN: Couldn't open {app_name}. Is it installed?")
        else:
            print(f"REN: {app_name} isn't supported on this operating system.")

    else:
        print("REN: I don't recognize that application.")


def tell_time():
    current_time = datetime.now().strftime("%I:%M %p")
    print(f"REN: It's {current_time}.")


def tell_date():
    current_date = datetime.now().strftime("%A, %d %B %Y")
    print(f"REN: Today is {current_date}.")


def search_google(query):
    url = "https://www.google.com/search?q=" + quote(query)
    webbrowser.open(url)
    print(f"REN: Searching Google for {query}...")


def show_help():
    print("""
REN COMMANDS:

open [application]  - Open an application
time                - Check the time
date                - Check today's date
search [something]  - Search Google
history             - Show previous commands
help                - Show available commands
exit                - Shut down REN
""")


def main():
    try:
        with open("user.json", "r") as file:
            user = json.load(file)
            name = user["name"]

    except FileNotFoundError:
        name = input("REN: What should I call you? ")

        with open("user.json", "w") as file:
            json.dump({"name": name}, file)

    print("REN Assistant")
    print("==========================")
    print(f"REN: Hello, {name}! How can I help you?")
    print("Type 'help' to see commands.")

    while True:
        command = input("\nYOU: ").lower().strip()

        if command == "":
            continue

        with open("history.txt", "a") as file:
            file.write(command + "\n")

        if command in ["exit", "quit", "shutdown"]:
            print("REN: Shutting down. Goodbye!")
            break

        elif command in ["hello", "hi", "hey", "good morning", "good evening"]:
            print(f"REN: Hey {name}! What's up?")

        elif command in ["thanks", "thank you"]:
            print("REN: You're welcome!")

        elif command in ["what is my name", "who am i"]:
            print(f"REN: Your name is {name}.")

        elif command in ["time", "what time is it"]:
            tell_time()

        elif command in ["date", "what is the date"]:
            tell_date()

        elif command.startswith(("open ", "launch ", "start ")):
            app_name = command.split(maxsplit=1)[1]
            open_app(app_name)

        elif command.startswith("search "):
            query = command.split(maxsplit=1)[1]

            if query:
                search_google(query)
            else:
                print("REN: What would you like me to search?")

        elif command == "history":
            try:
                with open("history.txt", "r") as file:
                    print("\nPrevious commands:")
                    print(file.read())
            except FileNotFoundError:
                print("REN: No command history found.")

        elif command == "help":
            show_help()

        else:
            print("REN: I don't understand that command. Type 'help'.")


if __name__ == "__main__":
    main()
