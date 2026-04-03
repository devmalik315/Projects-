import datetime
import webbrowser

import pyttsx3
import sounddevice as sd
import speech_recognition as sr


engine = pyttsx3.init()
engine.setProperty("rate", 170)
recognizer = sr.Recognizer()


def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    print("Listening...")
    sample_rate = 16000
    recording = sd.rec(sample_rate * 5, samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    audio = sr.AudioData(recording.tobytes(), sample_rate, 2)

    try:
        text = recognizer.recognize_google(audio).lower()
        print("You:", text)
        return text
    except sr.UnknownValueError:
        speak("I did not understand.")
    except sr.RequestError:
        speak("Internet is required for voice recognition.")
    return ""


def run_command(command):
    if "hello" in command:
        speak("Hello, how can I help you?")
    elif "time" in command:
        speak("The time is " + datetime.datetime.now().strftime("%I:%M %p"))
    elif "date" in command:
        speak("Today's date is " + datetime.datetime.now().strftime("%d %B %Y"))
    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")
    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")
    elif "search" in command:
        query = command.replace("search", "").strip()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")
            speak("Searching " + query)
        else:
            speak("Please say what to search.")
    elif command in ["exit", "quit", "stop"]:
        speak("Goodbye")
        return False
    else:
        speak("Command not found.")
    return True


def main():
    speak("Voice assistant started." 
    " Say 'hello', ask for the time or date, or give commands like 'open google' or 'search something'. Say 'exit' to stop.")
    running = True
    while running:
        command = listen()
        if command:
            running = run_command(command)


if __name__ == "__main__":
    main()
