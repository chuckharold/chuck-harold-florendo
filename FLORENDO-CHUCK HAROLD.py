import speech_recognition as sr
import pyttsx3
import pywhatkit
import wikipedia
import datetime
import webbrowser

wikipedia.set_lang("en")
engine = pyttsx3.init()

def speak(t):
    print("Assistant:", t)
    engine.say(t)
    engine.runAndWait()

def take():
    r = sr.Recognizer()
    try:
        with sr.Microphone() as s:
            print("Listening...")
            r.adjust_for_ambient_noise(s)
            a = r.listen(s)
            c = r.recognize_google(a).lower()
            print("You said:", c)
            return c
    except:
        speak("Sorry, I didn't catch that.")
        return ""

def clean(c):
    keys = ["who is", "what is", "how", "when", "where"]
    for k in keys:
        if k in c:
            return c.replace(k, "").strip()
    return c.strip()

def main():
    speak("Hello, how can I help you?")
    while True:
        c = take()
        if not c:
            continue
        elif "time" in c:
            speak(datetime.datetime.now().strftime('%I:%M %p'))
        elif "date" in c:
            speak(datetime.datetime.now().strftime('%B %d, %Y'))
        elif "open google" in c:
            webbrowser.open("https://google.com")
        elif "open youtube" in c:
            webbrowser.open("https://youtube.com")
        elif any(k in c for k in ["who is","what is","how","when","where"]):
            try:
                q = clean(c)
                print("Searching:", q)
                speak(wikipedia.summary(q, 2))
            except:
                speak("I couldn't find anything, speak again.")
        elif "play" in c:
            pywhatkit.playonyt(c.replace("play",""))
        elif "exit" in c or "stop" in c:
            speak("Goodbye, till we talk again :)")
            break
        else:
            speak("I don't understand.")

if __name__ == "__main__":
    main()