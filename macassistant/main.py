
import subprocess
import webbrowser
from datetime import datetime
from urllib.parse import quote

apps = {
    "calculator": "Calculator",
    "calc": "Calculator",
    "safari": "Safari",
    "spotify": "Spotify",
    "chrome": "Google Chrome",
    "notes": "Notes",
    "finder": "Finder",
    "vscode": "Visual Studio Code"
}


def open_app(app_name):
    app = apps.get(app_name)

    if app:
        try:
            subprocess.run(["open", "-a", app], check=True)
            print(f"REN: Opening {app}...")
        except subprocess.CalledProcessError:
            print(f"REN: Couldn't open {app}. Is it installed?")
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
help                - Show available commands
exit                - Shut down REN
""")


def main():
    print("mac assistant")
    print("name is REN")
    print("==========================")
    print("hi how can I help you")
    print("type 'help' to see commands.")

    while True:
        command = input("\nYOU: ").lower().strip()

        if command in ["exit", "quit", "shutdown"]:
            print("REN: Shutting down. Goodbye!")
            break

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

        elif command == "help":
            show_help()

        elif command == "":
            continue

        else:
            print("REN: I don't understand that command. Type 'help'.")


if __name__ == "__main__":
    main()
