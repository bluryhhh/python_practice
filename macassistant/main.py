import subprocess

print("how can i help?")
command = input("")

if "open" and "calculator" in command:
    subprocess.run(["open", "-a", "calculator"])
elif "open" in command and "safari" in command:
    subprocess.run(["open", "-a", "safari"])
elif "open" in command and "spotify" in command:
    subprocess.run(["open", "-a", "spotify"])

