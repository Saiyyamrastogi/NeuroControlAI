import speech_recognition as sr

print("SpeechRecognition Version:", sr.__version__)

for i, name in enumerate(sr.Microphone.list_microphone_names()):
    print(i, name)
    