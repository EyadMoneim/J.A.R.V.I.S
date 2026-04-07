import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import re
import os

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Jarvis is listening...")
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            print("You said:", command)
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            speak("Sorry, there was a problem with the service.")
            return ""

# Greeting
speak("Good evening sir, how can I assist you today?")

while True:
    command = listen()

    if "goodbye jarvis" in command or "goodbye" in command or "exit" in command:
        speak("Goodbye sir, have a great day!")
        break

    elif "jarvis" in command:
        speak("Yes sir, how can I help you?")

    elif "introduce yourself" in command:
        speak("I am JARVIS, your virtual assistant.")

    elif "how are you" in command or "how are you doing" in command:
        speak("I am just a program, but thank you for asking. How can I assist you today?")

    elif "youtube" in command or "open youtube" in command:
        speak("Opening YouTube now.")
        webbrowser.open("https://www.youtube.com")

    elif "google" in command or "open google" in command:
        speak("Opening Google now.")
        webbrowser.open("https://www.google.com")

    elif "time" in command:
        now = datetime.datetime.now()
        current_time = now.strftime("%I:%M %p")
        speak("The current time is " + current_time)

    elif "sum" in command or "+" in command:
        numbers = re.findall(r'\d+', command)
        if len(numbers) >= 2:
            num1 = int(numbers[0])
            num2 = int(numbers[1])
            result = num1 + num2
            speak(f"The summation of {num1} and {num2} is {result}")
        else:
            speak("I couldn't find two numbers to add.")

    elif "take a note" in command or "write a note" in command:
        speak("What would you like me to write?")
        note = listen()
        if note:
            with open("notes.txt", "a", encoding="utf-8") as file:
                file.write(note + "\n")
            speak("Note saved successfully.")
        else:
            speak("I didn't hear the note properly.")

    elif "search" in command or "find" in command:
        search_query = command.replace("search for", "").replace("find about", "").strip()
        if search_query:
            speak(f"Searching for {search_query} on Google.")
            webbrowser.open(f"https://www.google.com/search?q={search_query}")
        else:
            speak("Please specify what you want to search for.")

    elif "open" in command:
        app_name = command.replace("open", "").strip()
        if app_name:
            try:
                os.system(f"start {app_name}")
                speak(f"Opening {app_name}.")
            except Exception:
                speak(f"Sorry, I couldn't open {app_name}.")
        else:
            speak("Please specify the application you want to open.")

    elif "weather" in command:
        speak("Please tell me the city name.")
        city = listen()
        if city:
            webbrowser.open(f"https://www.weather.com/weather/today/l/{city}")
            speak(f"Opening weather information for {city}.")
        else:
            speak("I didn't catch the city name.")

    elif "play music" in command or "play a song" in command:
        speak("Sure, which song would you like to play sir?")
        song = listen()
        if song:
            speak(f"Playing {song} on YouTube.")
            webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
        else:
            speak("I didn't hear the song name properly.")

    elif "thanks" in command or "thank you" in command:
        speak("You're welcome! If you need anything else, just let me know.")

    else:
        speak("Sorry, I didn't understand that. Please try again.")
