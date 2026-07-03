import speech_recognition as sr

recognizer = sr.Recognizer()

with sr.Microphone() as source:
    print("Adjusting for background noise... please wait.")
    recognizer.adjust_for_ambient_noise(source, duration=1)
    print("Listening... speak now!")
    audio = recognizer.listen(source)
    print("Got audio, processing...")

try:
    text = recognizer.recognize_google(audio)
    print(f"You said: {text}")
except sr.UnknownValueError:
    print("Sorry, I couldn't understand what you said.")
except sr.RequestError as e:
    print(f"Could not connect to speech recognition service: {e}")