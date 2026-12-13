import os

if __name__ == "__main__":
    print("Welcome to RoboSpeaker 1.1, Created by Anushka")

    while True:
        x = input("Enter what you want me to speak: ")

        if x.lower() == "exit":
            break

        # Speak the text using Windows PowerShell
        text = x.replace("'", "''")
        command = (
            "powershell -NoProfile -Command "
            '"Add-Type -AssemblyName System.Speech; '
            "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
            f"$s.Speak('{text}')"
            '"'
        )
        os.system(command)