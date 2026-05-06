import speech_recognition as sr
import pyttsx3
import webbrowser
import time
import os
import pygame
import pyjokes  # For jokes
from deep_translator import GoogleTranslator
import requests  # For weather
import wikipedia  # pip install wikipedia
import tkinter as tk
from PIL import Image, ImageTk  # Pillow
import cv2  # OpenCV
import threading
import platform

# Inside your assistant_loop(), add this check:




# 🎵 Initialize pygame for music control
pygame.mixer.init()

# 🗣️ Speak function
def say(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

# 🎙️ Get mic
def get_microphone():
    try:
        mics = sr.Microphone.list_microphone_names()
        print("🎧 Available microphones:")
        for i, mic_name in enumerate(mics):
            print(f"  {i}: {mic_name}")
        if not mics:
            raise ValueError("No microphone detected.")
        print(f"\n✅ Using microphone: {mics[0]}")
        return sr.Microphone(device_index=0)
    except Exception as e:
        print("⚠️ Mic detection error:", e)
        return None

# 🎤 Listen (20 seconds)
def takecommand(mic):
    r = sr.Recognizer()
    with mic as source:
        print("🎤 Listening... (20 seconds)")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source, phrase_time_limit=20)
    try:
        print("🧠 Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"🗣️ You said: {query}")
        return query.lower()
    except:
        say("Sorry, I didn’t catch that.")
        return None

# 🌤️ Weather feature (free, no API key)
def get_weather(city_name):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        geo_url = f"https://nominatim.openstreetmap.org/search?q={city_name}&format=json"
        geo_resp = requests.get(geo_url, headers=headers, timeout=10).json()
        if not geo_resp:
            return f"Sorry, I couldn't find the city {city_name}."
        lat = geo_resp[0]["lat"]
        lon = geo_resp[0]["lon"]
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        weather_resp = requests.get(weather_url, headers=headers, timeout=10).json()
        current = weather_resp.get("current_weather", {})
        if not current:
            return f"Sorry, I couldn't get the weather for {city_name}."
        temp = current.get("temperature")
        wind = current.get("windspeed")
        weather_code = current.get("weathercode")
        weather_desc = {
            0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
            45: "Fog", 48: "Depositing rime fog", 51: "Light drizzle", 53: "Moderate drizzle",
            55: "Dense drizzle", 61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
            71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow", 80: "Slight rain showers",
            81: "Moderate rain showers", 82: "Violent rain showers",
        }.get(weather_code, "Unknown weather")
        return f"Weather in {city_name}: {weather_desc}, Temperature: {temp}°C, Wind Speed: {wind} km/h"
    except Exception as e:
        print("⚠️ Weather error:", e)
        return "Sorry, I couldn't get the weather right now."

# 🎶 Music Player
MUSIC_FOLDER = r"C:\Users\ALI REHAN\Desktop\delta\songs"
playlist = []
current_song_index = 0
volume = 0.5

def load_music():
    global playlist
    if not os.path.exists(MUSIC_FOLDER):
        os.makedirs(MUSIC_FOLDER)
    playlist = [os.path.join(MUSIC_FOLDER, f) for f in os.listdir(MUSIC_FOLDER) if f.endswith((".mp3", ".wav"))]
    print("🎵 Songs found:", playlist)
    if not playlist:
        say("No songs found in your songs folder.")
    else:
        say(f"Loaded {len(playlist)} songs from your songs folder.")

def play_music(index=0):
    global current_song_index
    if not playlist:
        say("No songs loaded.")
        return
    current_song_index = index % len(playlist)
    pygame.mixer.music.load(playlist[current_song_index])
    pygame.mixer.music.set_volume(volume)
    pygame.mixer.music.play()
    say(f"Playing {os.path.basename(playlist[current_song_index])}")

def stop_music():
    pygame.mixer.music.stop()
    say("Music stopped.")

def pause_music():
    pygame.mixer.music.pause()
    say("Music paused.")

def unpause_music():
    pygame.mixer.music.unpause()
    say("Music resumed.")

def next_song():
    global current_song_index
    current_song_index = (current_song_index + 1) % len(playlist)
    play_music(current_song_index)

def previous_song():
    global current_song_index
    current_song_index = (current_song_index - 1) % len(playlist)
    play_music(current_song_index)

def volume_up():
    global volume
    volume = min(volume + 0.1, 1.0)
    pygame.mixer.music.set_volume(volume)
    say("Volume increased.")

def volume_down():
    global volume
    volume = max(volume - 0.1, 0.0)
    pygame.mixer.music.set_volume(volume)
    say("Volume decreased.")

# 🔍 Google Search function
def google_search(query):
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)
    say(f"Searching Google for {query}")

# -------------------- VIDEO FEATURE -------------------- #
root = tk.Tk()
root.title("Delta Voice Assistant")
root.geometry("1080x608")  # Adjust to your liking

video_label = tk.Label(root)
video_label.place(x=0, y=0, relwidth=1, relheight=1)

cap = cv2.VideoCapture(r'C:\Users\ALI REHAN\Downloads\DELTA - RESIZE - Videobolt.net.mp4')  # Your video path

def play_video():
    ret, frame = cap.read()
    if ret:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = ImageTk.PhotoImage(Image.fromarray(frame))
        video_label.configure(image=img)
        video_label.image = img
    else:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # Reset to start
    root.after(33, play_video)  # Schedule next frame (~30fps)

play_video()  # Start the video loop

# -------------------- MAIN LOGIC -------------------- #
if __name__ == "__main__":
    # Greeting based on time
    hour = int(time.strftime("%H"))
    if hour < 12:
        say("Good morning! I am Delta.")
    elif hour < 18:
        say("Good afternoon! I am Delta.")
    else:
        say("Good evening! I am Delta.")

    mic = get_microphone()
    load_music()

    def assistant_loop():
        while True:
            query = takecommand(mic)
            if not query:
                continue

            # 🎶 Music Control
            if "play music" in query:
                play_music()
            elif "pause music" in query:
                pause_music()
            elif "resume music" in query:
                unpause_music()
            elif "stop music" in query:
                stop_music()
            elif "next song" in query:
                next_song()
            elif "previous song" in query:
                previous_song()
            elif "volume up" in query:
                volume_up()
            elif "volume down" in query:
                volume_down()

            # 🌐 Web / App Controls
            elif "open youtube" in query:
                webbrowser.open("https://www.youtube.com")
                say("Opening YouTube")
            elif "open google" in query:
                webbrowser.open("https://www.google.com")
                say("Opening Google")
            elif "open instagram" in query:
                webbrowser.open("https://www.instagram.com")
                say("Opening Instagram")
            elif "open facebook" in query:
                webbrowser.open("https://www.facebook.com")
                say("Opening Facebook")
            elif "open whatsapp" in query:
                webbrowser.open("https://web.whatsapp.com/")
                say("Opening WhatsApp")
            elif "open gmail" in query:
                webbrowser.open("https://www.gmail.com")
                say("Opening Gmail")
            elif "open linkedin" in query:
                webbrowser.open("https://www.linkedin.com/in/ali-rehan-arshad-82676437a/")
                say("Opening LinkedIn")
            elif "open github" in query:
                webbrowser.open("https://github.com/alirehanarshad")
                say("Opening GitHub")
            elif "open stack overflow" in query:
                webbrowser.open("https://stackoverflow.com")
                say("Opening Stack Overflow")
            elif "open twitter" in query or "open x" in query:
                webbrowser.open("https://twitter.com/home")
                say("Opening Twitter")

            # ⏰ Utilities
            elif "time" in query:
                say(f"The time is {time.strftime('%I:%M %p')}")
            elif "your name" in query:
                say("My name is Delta, your voice assistant.")

            # 🌍 Translation
            elif "translate" in query:
                say("Please say the text you want to translate.")
                text_to_translate = takecommand(mic)
                if text_to_translate:
                    try:
                        dest_lang = "ur" if "urdu" in query else "en"
                        translated_text = GoogleTranslator(source='auto', target=dest_lang).translate(text_to_translate)
                        print(f"🌐 Original: {text_to_translate}")
                        print(f"✅ Translated ({dest_lang}): {translated_text}")
                        say(f"The translation is: {translated_text}")
                    except Exception as e:
                        print("⚠️ Translation error:", e)
                        say("Sorry, I couldn’t translate that.")

            # 🔍 Google Search
            elif "search google" in query:
                say("What should I search on Google?")
                search_query = takecommand(mic)
                if search_query:
                    google_search(search_query)

            # 📖 Wikipedia Summary
            elif "wikipedia" in query:
                wiki_query = query.replace("wikipedia", "").strip()
                if not wiki_query:
                    say("Please tell me the topic or person name.")
                    wiki_query = takecommand(mic)
                try:
                    summary = wikipedia.summary(wiki_query, sentences=2)
                    print(f"📖 Wikipedia summary for {wiki_query}:\n{summary}")
                    say(summary)
                except wikipedia.exceptions.DisambiguationError:
                    say(f"There are multiple results for {wiki_query}. Please be more specific.")
                except wikipedia.exceptions.PageError:
                    say(f"Sorry, I could not find a Wikipedia page for {wiki_query}.")
                except Exception as e:
                    print("⚠️ Wikipedia error:", e)
                    say("Sorry, something went wrong while fetching Wikipedia.")

            # 📰 Daily news
            elif "news" in query:
                try:
                    news_url = "https://news.google.com/topstories?hl=en-IN&gl=IN&ceid=IN:en"
                    webbrowser.open(news_url)
                    say("Here are the latest news headlines from Google News.")
                except Exception as e:
                    print("⚠️ News error:", e)
                    say("Sorry, I couldn’t fetch news.")

            # 🌤️ Weather
            elif "weather" in query:
                say("Which city do you want the weather for?")
                city = takecommand(mic)
                if city:
                    weather_info = get_weather(city)
                    print(weather_info)
                    say(weather_info)

            # 😂 Tell a joke
            elif "joke" in query or "tell me a joke" in query:
                joke = pyjokes.get_joke()
                print(f"😂 Joke: {joke}")
                say(joke)

            # ❌ Exit command
            elif "exit" in query or "quit" in query or "stop delta" in query:
                say("Goodbye! Closing Delta.")
                break

            if "hello" in query or "hi" in query:
                  say("Hello! I am Delta, your voice assistant. How can I help you today?")     

            # Fallback
            else:
                say(f"You said: {query}")

    # Run assistant loop in a separate thread so GUI stays alive
    threading.Thread(target=assistant_loop, daemon=True).start()
    root.mainloop()
