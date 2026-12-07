# Day 11 - Voice Website Opener v2: same voice opener, cleaner with a dictionary
# What changed from v1: the long if/elif chain in website_opener() is replaced
# by a dictionary (sites) that maps a spoken word to its URL. Adding a new
# website now means adding ONE line to the dictionary, not a new elif.
# Trade-off to notice: v1 used `in` (substring) matching, v2 uses an exact
# dictionary lookup — so v2 only works if you say exactly "youtube", not
# "open youtube please".

import speech_recognition as sr  # SpeechRecognition: microphone input + Google speech-to-text
import webbrowser  # Opens URLs in the default browser
import pyttsx3  # Text-to-speech: makes the program speak back to you


# Recognizer: the object that listens and converts speech to text.
recognizer = sr.Recognizer()

# Engine: the text-to-speech engine. rate=180 = words per minute (a bit fast).
engine = pyttsx3.init()
engine.setProperty("rate", 180)


def speak(text):
    """Speak a message out loud AND print it, so you can see it too.

    engine.say() queues the text, engine.runAndWait() actually plays it
    and waits until it finishes before the program moves on.
    """
    print(text)
    engine.say(text)
    engine.runAndWait()


def listen_command():
    """Listen once through the microphone and return what you said as text.

    sr.Microphone() opens your mic as the audio source. recognizer.listen()
    records until you stop speaking. recognize_google() then sends that
    audio to Google and returns the recognised words.
    Returns the command in lowercase, or "" if it could not be understood.
    """
    with sr.Microphone() as source:
        speak("Listening...")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        command = command.lower()  # Lowercase so "YouTube" and "youtube" match the same way
        speak(f"You said: {command}")
        return command

    except:
        # Any error here (unclear speech, no internet, Google not reachable)
        # means: tell the user and return an empty command instead of crashing.
        speak("Sorry, I did not understand that.")
        return ""


# Dictionary mapping: spoken word -> what to open.
# This replaces v1's whole if/elif chain. One line per website.
# FIXED: the original code mapped "chrome" -> "chrome.exe" and
# "brave" -> "brave.exe". Those are program names, NOT URLs, and
# webbrowser.open() needs a URL — so they did not work. Fixed to the
# official pages instead (same fix as Day 10: chrome -> google.com/chrome/,
# brave -> brave.com). To actually LAUNCH the app you would use subprocess,
# not webbrowser — webbrowser only opens web pages.
sites = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "facebook": "https://www.facebook.com",
    "chrome": "https://www.google.com/chrome/",
    "brave": "https://brave.com"
}


def website_opener(command):
    """Open a website using the sites dictionary.

    `command in sites` checks whether the exact spoken word is a key in the
    dictionary. If yes, open its URL; if no, say it cannot be opened.
    This is shorter and easier to extend than v1 — but stricter: the command
    must match a key exactly ("youtube", not "open youtube").
    """
    if command in sites:
        speak("opening")
        # speak(f"Opening {command}")  # Nicer version: says WHICH site is opening
        webbrowser.open(sites[command])
    else:
        speak("Sorry, I can't open that website.")


# Main loop: keep listening forever until the user says "exit".
while True:
    command = listen_command()

    if "exit" in command:
        speak("Exiting...")
        break

    website_opener(command)
