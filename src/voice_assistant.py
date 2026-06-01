import speech_recognition as sr
import webbrowser

recognizer = sr.Recognizer()

while True:

    with sr.Microphone() as source:

        print("Listening...")

        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:

        command = recognizer.recognize_google(audio)

        command = command.lower()

        print("You said:", command)

        if "open chrome" in command:

            webbrowser.open("https://www.google.com")

            print("Opening Chrome")

        elif "open youtube" in command:

            webbrowser.open("https://www.youtube.com")

            print("Opening YouTube")

        elif "exit" in command:

            print("Goodbye")

            break

    except Exception as e:

        print("Error:", e)
        