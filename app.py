import os
import streamlit as st
import speech_recognition as sr
import pyttsx3
import requests

def get_weather(city: str) -> str:
    """Get the current weather for a given city name."""
    weather_key = os.getenv("OPENWEATHER_API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_key}&units=metric"
    
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        
        if response.status_code != 200:
            return f"Sorry, I couldn't find weather for {city}."
        
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"]
        return f"The weather in {city} is {description} with a temperature of {temp}°C."
    
    except Exception as e:
        return f"Sorry, I couldn't fetch the weather right now. Error: {e}"
from dotenv import load_dotenv
from groq import Groq

# ---- Setup ----
load_dotenv()
recognizer = sr.Recognizer()

groq_api_key = os.getenv("GROQ_API_KEY")

# Create Groq client
if "client" not in st.session_state:
    st.session_state.client = Groq(api_key=groq_api_key)

# Conversation history
if "history" not in st.session_state:
    st.session_state.history = []

def listen():

    try:
        with sr.Microphone() as source:

            st.info("Adjusting for background noise...")

            recognizer.adjust_for_ambient_noise(source, duration=1)

            st.info("Listening now... Speak!")

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )

        st.info("Recognizing speech...")

        text = recognizer.recognize_google(audio)

        return text

    except sr.WaitTimeoutError:
        st.error("Listening timed out. No speech detected.")
        return None

    except sr.UnknownValueError:
        st.error("Could not understand audio.")
        return None

    except sr.RequestError as e:
        st.error(f"Speech recognition service error: {e}")
        return None

    except Exception as e:
        st.error(f"Microphone error: {e}")
        return None
def ask_llm(user_text):

    # Add user message to history
    st.session_state.history.append(
        {"role": "user", "content": user_text}
    )

    response = st.session_state.client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=st.session_state.history
    )

    ai_reply = response.choices[0].message.content

    # Save AI reply
    st.session_state.history.append(
        {"role": "assistant", "content": ai_reply}
    )

    return ai_reply

def speak(text):

    try:
        engine = pyttsx3.init()

        engine.setProperty("rate", 170)

        voices = engine.getProperty("voices")

        if voices:
            engine.setProperty("voice", voices[0].id)

        engine.say(text)

        engine.runAndWait()

        engine.stop()

    except Exception as e:
        st.error(f"TTS Error: {e}")

# ---- UI ----
st.title("🎙️ AI Voice Assistant")
st.write("Click the button, then speak into your microphone.")

if st.button("🎤 Start Listening"):
    with st.spinner("Listening... speak now!"):
        user_text = listen()

    if user_text:
        with st.spinner("Thinking..."):
            ai_reply = ask_llm(user_text)
        speak(ai_reply)
       


else:
    st.warning("Sorry, I couldn't understand that. Try again.")
  

if st.button("🔄 Reset Conversation"):
    st.session_state.history = []
    config={"tools": [get_weather]}
    
    st.rerun()

# ---- Display conversation history ----
st.subheader("Conversation")
for message in st.session_state.history:

    if message["role"] == "user":
        st.markdown(f"**🧑 You:** {message['content']}")

    elif message["role"] == "assistant":
        st.markdown(f"**🤖 AI:** {message['content']}")