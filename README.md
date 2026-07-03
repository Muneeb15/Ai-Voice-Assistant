# 🎙️ AI Voice Assistant using Streamlit + Groq

An intelligent voice-based AI assistant built with Python, Streamlit, Groq LLMs, Speech Recognition, and Text-to-Speech capabilities.

This project allows users to interact with an AI assistant completely through voice commands. The assistant can listen to user speech, convert it into text, generate intelligent responses using Groq’s large language models, and reply back with spoken audio.

## Features

* Voice input using microphone
* AI responses powered by Groq LLMs
* Text-to-Speech voice replies
* Real-time weather information using OpenWeather API
* Conversation memory/history
* Interactive Streamlit web interface
* Fast inference using Groq API

## Technologies Used

* Python
* Streamlit
* Groq API
* SpeechRecognition
* pyttsx3 / gTTS
* OpenWeather API
* Requests
* dotenv

## How It Works

1. User clicks the microphone button.
2. SpeechRecognition captures and converts voice to text.
3. The text is sent to a Groq LLM.
4. The AI generates a response.
5. The assistant speaks the response aloud.
6. Chat history is displayed in the Streamlit interface.

## Environment Variables

Create a `.env` file and add:

```env
GROQ_API_KEY=your_groq_api_key
OPENWEATHER_API_KEY=your_weather_api_key
```

## Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the Streamlit app:

```bash
streamlit run app.py
```

## Use Cases

* Personal AI assistant
* Voice-controlled chatbot
* AI learning projects
* Python + AI integration practice
* Smart desktop assistant prototype



