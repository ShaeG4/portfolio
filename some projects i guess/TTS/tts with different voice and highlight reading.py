import tkinter as tk
from tkinter import ttk
import pyttsx3
#initialising the TTS engine
engine = pyttsx3.init()
#Get available voices
voices = engine.getProperty('voices')
#Create the main window
root=tk.Tk()
root.title("Text to speech")
root.geometry("700x200")
root.resizable(True,True)

#Tkinter StringVar for text and selected voice 
text_var = tk.StringVar()
voice_var = tk.StringVar()
repeating = False #flag to control repeating speech

#GUI element
frame = tk.LabelFrame(root,text="text to speech",font=("arial", 12),bd=1)
frame.pack(fill="both",expand="yes",padx=20,pady=10)
tk.Label(frame, text="Text:", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)

#Create the enry widget (refernce later )
text_entry = tk.Entry(frame,textvariable=text_var, font=("arial",12),width=25, bd=5)
text_entry.pack(side=tk.LEFT,padx=10)

#vocie dropdown feature
voice_label = tk.Label(frame, text="select voice:", font =("arial",12)).pack(pady=5)
voice_names= [v.name for v in voices]
voice_dropdown = ttk.Combobox(root, textvariable=voice_var, values=voice_names, font=("Arial", 12), state="readonly")
voice_dropdown.pack(pady=5)
voice_dropdown.current(0) #set default voice to first in list


#DEF FUNCTIONS
def speaknow():
    text_to_say = ""
    if text_entry.selection_present():
        text_to_say = text_entry.selection_get.strip()
    else:
        text_to_say = text_var.get().strip()
    if not text_to_say:
        print("no text provided to speak")
        return
    # Set selected voice
    selected_voice_name = voice_var.get()
    for v in voices:
        if v.name == selected_voice_name:
            engine.setProperty('voice', v.id)
            break
    #speech properties
    engine.setProperty("rate",150) #set speech rate
    engine.setProperty("volume",0.8) #set volume level
    engine.say(text_to_say)
    engine.runAndWait() 
    engine.stop()

def repeat_speak():
    if not repeating:
        return
    speaknow()
    root.after(3000, repeat_speak) #repeat every 3 seconds

#starts the repeating loop
def start_repeating():
    global repeating
    reapting = True 
    repeat_speak()

#stops the repeating loop
def stop_repeating():
    global repeating
    repeating = False
    engine.stop()

#GUI BUTTON
tk.Button(root, text="Speak Once", font=("Arial", 12), bg="green", fg="white", command=speaknow).pack(pady=5)

tk.Button(root, text="Start Repeat", font=("Arial", 12),bg="blue", fg="white", command=start_repeating).pack(pady=5)

tk.Button(root, text="Stop", font=("Arial", 12), bg="red", fg="white", command=stop_repeating).pack(pady=5)
root.mainlosop()

