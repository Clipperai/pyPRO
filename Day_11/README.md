# Day 11 — Voice Website Opener & Error Handling

**Focus:** speech recognition + text-to-speech (voice commands), dictionaries, and `try` / `except` error handling.

## Files in this day

- **Auto_voice.py** — Voice Website Opener v1: speak a website name ("youtube", "google", "facebook") and it opens in your browser. Uses an `if` / `elif` chain and substring matching, so "open youtube please" works too.
- **Auto_voice_v2.py** — Voice Website Opener v2: same idea, but the `if` / `elif` chain is replaced by a dictionary mapping spoken words to URLs — adding a site is now one line. Stricter: you must say the exact word ("youtube", not "open youtube please").
- **Error_handling.py** — Divide two numbers safely: `try` / `except` with a separate message for each error — `ValueError` (not a number) and `ZeroDivisionError` (dividing by zero).
- **requirements.txt** — the 3 packages the voice opener needs.

## What I learned

- `speech_recognition` + `pyttsx3`: listen with the microphone, recognise speech with Google, speak back with text-to-speech
- A dictionary can replace a long `if` / `elif` chain — cleaner, and one line to add a new option
- `try` / `except`: catch a *specific* error (`ValueError`, `ZeroDivisionError`) and give a clear message, instead of crashing — or instead of a bare `except:` that hides what went wrong
- `webbrowser.open()` needs a full URL, not a program name like `chrome.exe` — fixed in both voice files (Chrome → `google.com/chrome/`, Brave → `brave.com`, same as Day 10)

## How to run

```
pip install -r requirements.txt
python Auto_voice.py
python Auto_voice_v2.py
python Error_handling.py
```

Say "exit" to stop the voice opener.

Part of my 30-day Python challenge (pyPRO).
