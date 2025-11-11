import tkinter as tk  # importing tkinter for GUI
import pyttsx3        # importing pyttsx3 library for text to speech


# initialising the TTS engine
engine = pyttsx3.init()  # initialising the TTS engine with the default driver for your OS

def speaknow():
    engine.say(textv.get())
    engine.runAndWait()
    engine.stop()
# this is the function that runs when the "Speak" button is clicked.
# it takes the text from the GUI (textv.get()), tells the engine to say it,
# plays the audio (using runAndWait) and then stops the engine


# setting up the GUI
root = tk.Tk()
textv = tk.StringVar()  # creating a string variable to hold the text from the input field

# Creating the frame and widgets
obj = tk.LabelFrame(root, text="Text to speech", font=20, bd=1)
obj.pack(fill="both", expand="yes", padx=20, pady=10)
# LabelFrame groups related widgets inside a box labeled "Text to speech"

# Creating a label widget that says "Text"
lb1 = tk.Label(obj, text="Text", font=30)
lb1.pack(side=tk.LEFT, padx=5)

# adds a text input field connected to the textv string variable
text = tk.Entry(obj, textvariable=textv, font=20, width=20, bd=5)
text.pack(side=tk.LEFT,  padx=10)

# creates a green button that says "Speak" and calls the speaknow function when clicked
btn = tk.Button(obj, text="Speak", font=20, bg="green", fg="red", command=speaknow)
btn.pack(side=tk.LEFT, padx=10)


# WINDOW SETTINGS:
root.title("Text to speech")
root.geometry("700x200")
root.resizable(False, False)
root.mainloop()

# Sets window title and size
# Disables window resizing
# mainloop() starts the GUI event loop (keeps it running until closed)JAMIRE