import os
import speech_recognition as sr
import pyttsx3
from dotenv import load_dotenv
from google import genai

# ---- Setup ----
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

recognizer = sr.Recognizer()
tts_engine = pyttsx3.init()

def listen():
    """Capture voice and convert to text"""
    with sr.Microphone() as source:
        print("\nAdjusting for background noise...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Listening... speak now!")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I didn't catch that.")
        return None
    except sr.RequestError as e:
        print(f"Speech service error: {e}")
        return None

def ask_llm(user_text):
    """Send text to Gemini and get a reply"""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_text
    )
    return response.text

def speak(text):
    """Convert text to speech"""
    print(f"AI: {text}")
    tts_engine.say(text)
    tts_engine.runAndWait()

# ---- Main loop ----
print("Voice Assistant started. Say 'exit' or 'stop' to quit.\n")

while True:
    user_text = listen()

    if user_text is None:
        continue

    if user_text.lower().strip() in ["exit", "stop"]:
        speak("Goodbye!")
        break

    ai_reply = ask_llm(user_text)
    speak(ai_reply)