import pyttsx3

engine = pyttsx3.init()

print("Engine Loaded")

voices = engine.getProperty('voices')

for voice in voices:
    print("Voice:", voice.id)

engine.say("Hello Bappa")
engine.runAndWait()

print("Finished")
