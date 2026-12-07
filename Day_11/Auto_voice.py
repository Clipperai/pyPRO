# Day 11 - Voice Website Opener v1: open websites with your voice
# What it does: listens to your voice through the microphone, converts
# speech to text with Google Speech Recognition, then opens the matching
# website in your browser. Say "exit" to stop it.
# New concepts: speech_recognition (listen + recognise), pyttsx3 (speak),
# if/elif matching, while True loop.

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


def website_opener(command):
    """Open a website based on the spoken command.

    Uses `in` (substring) matching, so "open youtube please" still works —
    the word "youtube" just has to appear somewhere in the command.
    Each branch opens a URL; webbrowser.open() needs a full URL.
    FIXED: the original code used webbrowser.open("chrome.exe") here.
    That does NOT work — "chrome.exe" is a program name, not a URL, so
    the browser does not know what to open. Fixed to Chrome's official
    page URL instead. (To actually LAUNCH the Chrome app itself you would
    use subprocess, not webbrowser — webbrowser only opens web pages.)
    """
    if "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "facebook" in command:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
    elif "chrome" in command:
        speak("Opening Chrome")
        webbrowser.open("https://www.google.com/chrome/")
    else:
        speak("Sorry, I can't open that website.")


# Main loop: keep listening forever until the user says "exit".
while True:
    command = listen_command()

    if "exit" in command:
        speak("Exiting...")
        break

    website_opener(command)
