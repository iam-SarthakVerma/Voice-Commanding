from flask import Flask, render_template, request, jsonify
import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser as wb
import os
import random
import pyautogui
import subprocess
import threading
import requests
import json

# Initialize Flask app
app = Flask(__name__)

# Initialize speech recognizer
recognizer = sr.Recognizer()
speech_lock = threading.Lock()
# Global engine initialization with error handling
def get_engine():
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)  # Change index for different voices
        engine.setProperty('rate', 175)  # Speed of speech
        engine.setProperty('volume', 0.9)  # Volume level
        return engine
    except Exception as e:
        print(f"Error initializing speech engine: {e}")
        return None

# Function to speak audio with improved threading
def speak(audio):
    engine = get_engine()

    if engine:
        try:
            engine.say(audio)
            engine.runAndWait()
            engine.stop()
        except Exception as e:
            print(f"Speech error: {e}")

# Function to get current time
def time():
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The current time is {current_time}")
    return current_time

# Function to get today's date
def date():
    today = datetime.datetime.now().strftime("%A, %d %B %Y")
    speak(f"Today's date is {today}")
    return today

# Function to greet based on time
def greet():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        greeting = "Good Morning!"
    elif 12 <= hour < 18:
        greeting = "Good Afternoon!"
    else:
        greeting = "Good Evening!"
    speak(greeting + " How can I assist you today?")
    return greeting

# Function to open a website
def open_website(site_name, url):
    wb.open(url)
    speak(f"Opening {site_name}")

# Function to search Google
def search_google(query):
    url = f"https://www.google.com/search?q={query}"
    wb.open(url)
    speak(f"Searching Google for {query}")
    return f"Searching for {query}"

# Function to get weather data
def get_weather(city="Bhopal"):
    api_key = "f6c0c6e628cc47df957184645242212"
    base_url = "http://api.weatherapi.com/v1/current.json?"
    complete_url = f"{base_url}key={api_key}&q={city}&aqi=no"
    
    try:
        response = requests.get(complete_url, timeout=5)
        data = response.json()
        
        if "current" in data:
            current_weather = data["current"]
            temp = current_weather["temp_c"]
            condition = current_weather["condition"]["text"]
            humidity = current_weather.get("humidity", "N/A")
            wind_speed = current_weather.get("wind_kph", "N/A")
            
            result = f"The temperature in {city} is {temp}°C with {condition}. Humidity is {humidity}% and wind speed is {wind_speed} km/h."
            speak(f"The temperature in {city} is {temp} degrees celsius with {condition}")
            return result
        else:
            speak("City not found.")
            return "City not found."
    except Exception as e:
        speak("Unable to fetch weather data.")
        print(f"Error: {e}")
        return "Error fetching weather data."

# Function to adjust system volume
def adjust_volume(action):
    try:
        if os.name == "posix":  # Linux/Mac
            if action == "up":
                subprocess.call(["amixer", "-D", "pulse", "sset", "Master", "10%+"])
                speak("Volume turned up.")
                return "Volume turned up."
            elif action == "down":
                subprocess.call(["amixer", "-D", "pulse", "sset", "Master", "10%-"])
                speak("Volume turned down.")
                return "Volume turned down."
            elif action == "mute":
                subprocess.call(["amixer", "-D", "pulse", "sset", "Master", "toggle"])
                speak("Volume muted.")
                return "Volume toggled."
        elif os.name == "nt":  # Windows
            import ctypes
            user32 = ctypes.windll.user32
            if action == "up":
                for _ in range(5):
                    user32.keybd_event(0xAF, 0, 0, 0)
                speak("Volume turned up.")
                return "Volume turned up."
            elif action == "down":
                for _ in range(5):
                    user32.keybd_event(0xAE, 0, 0, 0)
                speak("Volume turned down.")
                return "Volume turned down."
            elif action == "mute":
                user32.keybd_event(0xAD, 0, 0, 0)
                speak("Volume muted.")
                return "Volume muted."
        else:
            speak("Unsupported OS for volume adjustment.")
            return "Unsupported OS for volume adjustment."
    except Exception as e:
        speak("Unable to adjust volume.")
        print(f"Error: {e}")
        return "Error adjusting volume."

# Function to get news
def get_news():
    news = [
        "Stock markets hit record highs today.",
        "Scientists discovered a new planet similar to Earth.",
        "The local sports team won their championship game.",
        "New technology trends are emerging in the AI industry.",
        "Global warming is causing significant changes in weather patterns.",
        "A new species of bird has been discovered in the Amazon rainforest.",
        "The government has announced new policies to boost the economy.",
        "Breakthrough in quantum computing achieved by researchers."
    ]
    
    random_news = random.choice(news)
    speak(random_news)
    return random_news

# Function to get calculation result
def calculate(expression):
    try:
        result = eval(expression)
        speak(f"The result is {result}")
        return f"Result: {result}"
    except Exception as e:
        speak("Invalid calculation")
        return "Invalid calculation"

# Flask routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    data = request.json
    command = data.get("command", "").lower()
    
    response = {"response": "", "type": "text"}
    
    if "time" in command:
        response["response"] = time()
        
    elif "date" in command:
        response["response"] = str(date())
        
    elif "greet" in command or "hello" in command or "hi" in command:
        response["response"] = greet()
        
    elif "wikipedia" in command or "search wikipedia" in command:
        try:
            speak("Searching Wikipedia...")

            query = command.replace("wikipedia", "")
            query = query.replace("search", "")
            query = query.strip()

            if not query:
                response["response"] = "Please tell me what you want to search."
                speak("Please tell me what you want to search.")

            else:
                url = "https://en.wikipedia.org/api/rest_v1/page/summary/" + query.replace(" ", "_")

                result = requests.get(
                    url,
                    headers={"User-Agent": "VoiceAssistant/1.0"},
                    timeout=10
                )

            if result.status_code == 200:
                data = result.json()

                if "extract" in data:
                    answer = data["extract"]

                    response["response"] = answer
                    speak(answer[:300])
                else:
                    response["response"] = "No information found on Wikipedia."
                    speak("No information found on Wikipedia.")

            else:
                response["response"] = "I couldn't find that on Wikipedia."
                speak("I couldn't find that on Wikipedia.")

        except Exception as e:
            print("Wikipedia Error:", repr(e))
            response["response"] = f"Wikipedia error: {str(e)}"
            speak("There was an error searching Wikipedia.")
            
    elif "weather" in command:
        city = command.replace("weather", "").replace("in", "").strip() or "Bhopal"
        response["response"] = get_weather(city)
        response["type"] = "weather"
        
    elif "search" in command or "google" in command:
        query = command.replace("search", "").replace("google", "").replace("for", "").strip()
        response["response"] = search_google(query)
        
    elif "open youtube" in command:
        open_website("YouTube", "https://www.youtube.com")
        response["response"] = "Opening YouTube"
        
    elif "open google" in command:
        open_website("Google", "https://www.google.com")
        response["response"] = "Opening Google"
        
    elif "open github" in command:
        open_website("GitHub", "https://www.github.com")
        response["response"] = "Opening GitHub"
        
    elif "screenshot" in command:
        try:
            img = pyautogui.screenshot()
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            img_path = os.path.expanduser(f"~/Pictures/screenshot_{timestamp}.png")
            img.save(img_path)
            speak("Screenshot captured successfully")
            response["response"] = f"Screenshot saved at {img_path}"
        except Exception as e:
            speak("Unable to take screenshot")
            response["response"] = "Error capturing screenshot"
            
    elif "volume up" in command:
        response["response"] = adjust_volume("up")
        
    elif "volume down" in command:
        response["response"] = adjust_volume("down")
        
    elif "mute" in command or "volume mute" in command:
        response["response"] = adjust_volume("mute")
        
    elif "calculate" in command or "calc" in command:
        expression = command.replace("calculate", "").replace("calc", "").strip()
        response["response"] = calculate(expression)
        
    elif "joke" in command:
        jokes = [
            "Why don't skeletons fight each other? Because they don't have the guts!",
            "Why was the math book sad? It had too many problems.",
            "Why did the scarecrow win an award? Because he was outstanding in his field!",
            "What do you call a fake noodle? An impasta!",
            "Why don't scientists trust atoms? Because they make up everything!"
        ]
        joke = random.choice(jokes)
        speak(joke)
        response["response"] = joke
        
    elif "news" in command:
        response["response"] = get_news()
        response["type"] = "news"
        
    elif "wish me" in command:
        wishes = [
            "Hello! How are you doing?",
            "It seems a good day today. How are you?",
            "The day is bright and so are you. Let's get working!",
            "Great to see you! How can I help you today?"
        ]
        wish = random.choice(wishes)
        speak(wish)
        response["response"] = wish
        
    elif "offline" in command or "exit" in command or "goodbye" in command:
        speak("Goodbye! Have a great day!")
        response["response"] = "Goodbye!"

    elif (
        command.startswith("who is") or
        command.startswith("what is") or
        command.startswith("where is") or
        command.startswith("when was") or
        command.startswith("tell me about")
        ):
        try:
            speak("Let me search for that.")

            query = command

            prefixes = [
                "who is",
                "what is",
                "where is",
                "when was",
                "tell me about"
            ]

            for prefix in prefixes:
                if query.startswith(prefix):
                    query = query.replace(prefix, "", 1).strip()
                    break

            url = "https://en.wikipedia.org/api/rest_v1/page/summary/" + query.replace(" ", "_")

            result = requests.get(
                url,
                headers={"User-Agent": "VoiceAssistant/1.0"},
                timeout=10
            )

            if result.status_code == 200:
                data = result.json()

                if data.get("extract"):
                    answer = data["extract"]

                    response["response"] = answer
                    speak(answer[:300])

                else:
                    response["response"] = "I couldn't find an answer."
                    speak("I couldn't find an answer.")

            else:
                response["response"] = "I couldn't find information about " + query
                speak("I couldn't find that information.")

        except Exception as e:
            print("Question Error:", repr(e))
            response["response"] = "Sorry, I couldn't find an answer."
            speak("Sorry, I couldn't find an answer.")
        
    else:
        response["response"] = "I didn't understand that command. Please try again."
        speak("I didn't understand that command.")
    
    return jsonify(response)

@app.route('/commands', methods=['GET'])
def commands():
    """Return list of available commands"""
    command_list = {
        "commands": [
            "time", "date", "weather in [city]", "wikipedia [query]",
            "search [query]", "open youtube", "open google", "open github",
            "screenshot", "volume up", "volume down", "mute",
            "joke", "news", "calculate [expression]", "greet", "goodbye"
        ]
    }
    return jsonify(command_list)

if __name__ == '__main__':
    app.run(debug=True, threaded=True)
