import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os

# pip install pocketsphinx


recognizer = sr.Recognizer()
engine = pyttsx3.init() 
newsapi = "9fe46b5a68cc4a9cacb6899527bbb2db"
def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3') 

    # Initialize Pygame mixer
    pygame.mixer.init()

    # Load the MP3 file
    pygame.mixer.music.load('temp.mp3')

    # Play the MP3 file
    pygame.mixer.music.play()

    # Keep the program running until the music stops playing
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    pygame.mixer.music.unload()
    os.remove("temp.mp3") 

def aiProcess(command):
    client = OpenAI(api_key="sk-proj-xxxxxxxxxxxxxxxx",
    )

    completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud. Give short responses please"},
        {"role": "user", "content": command}
    ]
    )

    return completion.choices[0].message.content

def processCommand(c):
    c = c.lower()

    if "google" in c:
        webbrowser.open("https://google.com")

    elif "facebook" in c:
        webbrowser.open("https://facebook.com")

    elif "youtube" in c:
        webbrowser.open("https://youtube.com")

    elif "linkedin" in c:
        webbrowser.open("https://linkedin.com")

    elif c.startswith("play"):
        try:
            song = c.split(" ")[1]
            link = musicLibrary.music[song]
            webbrowser.open(link)
        except:
            speak("Song not found")

    elif "news" in c.lower():
        response = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        if response.status_code == 200:
            data = response.json()
            articles = data.get("articles", [])
            if articles:
                speak("Here are the top news headlines:")
                for i, article in enumerate(articles[:5], start=1):
                    speak(f"{i}. {article['title']}")
            else:
                speak("No news articles found.")
        else:
            speak("News API key not configured")

    else:
        speak("Command not recognized")



if __name__ == "__main__":
    speak("Initializing Jarvis")

    r = sr.Recognizer()

    while True:
        try:
            with sr.Microphone() as source:
                print("recornize...")

                r.adjust_for_ambient_noise(source, duration=1)

                audio = r.listen(
                    source,
                    timeout=10,
                    phrase_time_limit=5
                )

            word = r.recognize_google(audio, language="en-IN")
            print("Detected:", word)

            if "jarvis" in word.lower():

                speak("Yes")

                with sr.Microphone() as source:
                    print("Jarvis Active...")

                    r.adjust_for_ambient_noise(source, duration=1)

                    audio = r.listen(
                        source,
                        timeout=10,
                        phrase_time_limit=8
                    )

                command = r.recognize_google(
                    audio,
                    language="en-IN"
                )

                command = command.lower().replace(
                    "jarvis", ""
                ).strip()

                print("Command:", command)

                processCommand(command)

        except sr.WaitTimeoutError:
            print("No speech detected")

        except sr.UnknownValueError:
            print("Could not understand audio")

        except Exception as e:
            print(f"Error: {type(e).__name__}: {e}")