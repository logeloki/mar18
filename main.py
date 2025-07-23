import os
import time
import pyttsx3
import pyautogui
import speech_recognition as sr
from google import genai
client = genai.Client(api_key="YOUR_API_KEY")


def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print('Listening...')
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print('Recognizing...')
        query = r.recognize_google(audio, language='en-in')
        return query

    except Exception as e:
        print(e)
        print('Say that again please...')
        return 'None'
    
def speak(audio):
    engine = pyttsx3.init()
    engine.say(audio)
    engine.runAndWait()


def generate_response(prompt):
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt,
    )

    return response.text

def write_to_notepad(text):
    os.system("start notepad")
    time.sleep(2)
    pyautogui.write(text, interval=0.01)
    speak(text)


input = ''
speak("Hello, I am Jarvis. How can I help you today?")
while input != 'exit':
    input = takeCommand()
    print(f'User: {input}')
    print('Processing...')
    if 'start' in input:
        os.system(input)
    else:
        response = generate_response(input)
        modified_responce = ''
        for chr in response:
            if chr != '*':
                modified_responce += chr
        response = modified_responce
        if 'notepad' in input.lower():
            write_to_notepad(response)
        else:
            print(f'Jarvis: {response}')
            speak(response)
