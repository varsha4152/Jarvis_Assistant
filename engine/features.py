import os
import re
from shlex import quote
import sqlite3
import struct
import subprocess
import time
import webbrowser
import pygame
import eel
import pvporcupine
import pyaudio
import pyautogui
from engine.command import speak
from engine.config import ASSISTANT_NAME
import pywhatkit as kit


from engine.helper import extract_yt_term, remove_words
from hugchat import hugchat

con = sqlite3.connect("jarvis.db")
cursor=con.cursor()
 



# playing assistant sound function
@eel.expose
def playAssistantSound():
    music_dir="www\\assets\\start_sound.mp3"
    pygame.mixer.init()
    pygame.mixer.music.load(music_dir)
    pygame.mixer.music.play()

    # wait until sound finishes
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)


def openCommand(query):
    query = query.replace(ASSISTANT_NAME, "")
    query = query.replace("open", "")
    query.lower()

    
    app_name = query.strip()

    if app_name == "":
        speak("not found")
        return

    try:
        # ---------- SYSTEM COMMAND ----------
        cursor.execute(
            "SELECT path FROM sys_command WHERE name = ?", (app_name,))
        results = cursor.fetchall()

        if results:
            speak("opening " + app_name)
            os.startfile(results[0][0])
            return   # 🔥 IMPORTANT

        # ---------- WEB COMMAND ----------
        cursor.execute(
            "SELECT url FROM web_command WHERE name = ?", (app_name,))
        results = cursor.fetchall()

        if results:
            speak("opening " + app_name)
            webbrowser.open(results[0][0])
            return   # 🔥 IMPORTANT

        # ---------- FALLBACK ----------
        speak("opening " + app_name)
        os.system("start " + app_name)
        return

    except Exception as e:
        speak("something went wrong")
        print(e)


    

    if query!="":
        speak("Opening "+query)
        os.system("start "+query)
    else:
        speak("not found")
def PlayYoutube(query):
    search_term = extract_yt_term(query)
    speak("Playing "+search_term+" on YouTube")
    kit.playonyt(search_term)


def hotword():
    porcupine=None
    paud=None
    audio_stream=None
    try:
       
        # pre trained keywords    
        porcupine=pvporcupine.create(keywords=["jarvis","alexa"]) 
        paud=pyaudio.PyAudio()
        audio_stream=paud.open(rate=porcupine.sample_rate,channels=1,format=pyaudio.paInt16,input=True,frames_per_buffer=porcupine.frame_length)
        
        # loop for streaming
        while True:
            keyword=audio_stream.read(porcupine.frame_length)
            keyword=struct.unpack_from("h"*porcupine.frame_length,keyword)

            # processing keyword comes from mic 
            keyword_index=porcupine.process(keyword)

            # checking first keyword detetcted for not
            if keyword_index>=0:
                print("hotword detected")

                # pressing shorcut key win+j
                import pyautogui as autogui
                autogui.keyDown("win")
                autogui.press("j")
                time.sleep(2)
                autogui.keyUp("win")
                
    except:
        if porcupine is not None:
            porcupine.delete()
        if audio_stream is not None:
            audio_stream.close()
        if paud is not None:
            paud.terminate()

def extract_yt_term(Command):
   
    pattern = r"play\s+(.*?)\s+on\s+youtube"
    match=re.search(pattern,Command,re.IGNORECASE)
    return match.group(1) if match else None

#### 8. Create find contacts number Function in features.py

# find contacts
def findContact(query):
    
    
    words_to_remove = [ASSISTANT_NAME, 'make', 'a', 'to', 'phone', 'call', 'send', 'message', 'wahtsapp', 'video']
    query = remove_words(query, words_to_remove)

    try:
        query = query.strip().lower()
        cursor.execute("SELECT mobile_no FROM contacts WHERE LOWER(name) LIKE ? OR LOWER(name) LIKE ?", ('%' + query + '%', query + '%'))
        results = cursor.fetchall()
        print(results[0][0])
        mobile_number_str = str(results[0][0])
        if not mobile_number_str.startswith('+91'):
            mobile_number_str = '+91' + mobile_number_str

        return mobile_number_str, query
    except:
        speak('not exist in contacts')
        return 0, 0
    

#### 9. Create Whatsapp Function in features.py


def whatsApp(mobile_no, message, flag, name):

    if flag == 'message':
        target_tab = 12
        jarvis_message = "message send successfully to "+name

    elif flag == 'call':
        target_tab = 7
        message = ''
        jarvis_message = "calling to "+name

    else:
        target_tab = 6
        message = ''
        jarvis_message = "staring video call with "+name

    # Encode the message for URL
    encoded_message = quote(message)

    # Construct the URL
    whatsapp_url = f"whatsapp://send?phone={mobile_no}&text={encoded_message}"

    # Construct the full command
    full_command = f'start "" "{whatsapp_url}"'

    # Open WhatsApp with the constructed URL using cmd.exe
    subprocess.run(full_command, shell=True)
    time.sleep(5)
    subprocess.run(full_command, shell=True)
    
    pyautogui.hotkey('ctrl', 'f')

    for i in range(1, target_tab):
        pyautogui.hotkey('tab')

    pyautogui.hotkey('enter')
    speak(jarvis_message)

# Chat Bot
def ChatBot(query):
    user_input = query.lower()
    chatbot = hugchat.ChatBot(cookie_path = r"engine\cookies.json")
    id = chatbot.new_conversation()
    chatbot.change_conversation(id)
    response = chatbot.chat(user_input)
    print(response)
    speak(response)
    return response

# Android Automation

def makeCall(Name, mobileNo):
    mobileNo = mobileNo.replace(" ", "").replace("-","")
    speak("Calling"+Name)
    command = f'adb shell am start -a android.intent.action.CALL -d tel:{mobileNo}'
    subprocess.run(command, shell=True)
