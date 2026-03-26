import datetime
from gtts import gTTS
import pygame
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key securely
api_key = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

# Initialize pygame
pygame.mixer.init()

def speak(text):
    filename = "voice.mp3"
    
    try:
        tts = gTTS(text=text, lang='en')
        tts.save(filename)

        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            continue

        pygame.mixer.music.unload()
        os.remove(filename)

    except Exception as e:
        print("Error in speech:", e)


def ai_response(text):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": text}]
        )
        return response.choices[0].message.content

    except Exception as e:
        return "Sorry, I am facing some technical issue."


while True:
    user = input("You: ")

    if user.lower() == "exit":
        speak("Exiting goodbye")
        print("Bot: Exiting goodbye")
        break

    response = ai_response(user)

    print("Bot:", response)
    speak(response)