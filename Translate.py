import os
from tkinter import *
from tkinter import ttk
import tkinter as tk
import pyttsx3
from PIL import Image, ImageTk
from deep_translator import GoogleTranslator

# Initialize the text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate',150)
voices = engine.getProperty('voices')
# Select voice (0 for male, 1 for female, etc.)
engine.setProperty('voice', voices[1].id)
# Function to speak text
def speak_Finaltext():
    Speaktext = sourceDesti.get(1.0, END).strip() #removes the whitespace and all other tabs
    if Speaktext:
        engine.say(Speaktext)
        engine.runAndWait()

# Create an instance of GoogleTranslator
translator = GoogleTranslator()

# Get the list of supported languages
languages = translator.get_supported_languages(as_dict=True)

# Convert the dictionary of languages to a list of language names
# Custom mapping of language codes to full names
custom_languages = {
    'af': 'Afrikaans',
    'sq': 'Albanian',
    'am': 'Amharic',
    'ar': 'Arabic',
    'hy': 'Armenian',
    'az': 'Azerbaijani',
    'eu': 'Basque',
    'be': 'Belarusian',
    'bn': 'Bengali',
    'bs': 'Bosnian',
    'bg': 'Bulgarian',
    'ca': 'Catalan',
    'ceb': 'Cebuano',
    'zh-cn': 'Chinese (Simplified)',
    'zh-tw': 'Chinese (Traditional)',
    'co': 'Corsican',
    'hr': 'Croatian',
    'cs': 'Czech',
    'da': 'Danish',
    'nl': 'Dutch',
    'en': 'English',
    'eo': 'Esperanto',
    'et': 'Estonian',
    'fi': 'Finnish',
    'fr': 'French',
    'fy': 'Frisian',
    'gl': 'Galician',
    'ka': 'Georgian',
    'de': 'German',
    'el': 'Greek',
    'gu': 'Gujarati',
    'ht': 'Haitian Creole',
    'ha': 'Hausa',
    'haw': 'Hawaiian',
    'he': 'Hebrew',
    'hi': 'Hindi',
    'hmn': 'Hmong',
    'hu': 'Hungarian',
    'is': 'Icelandic',
    'ig': 'Igbo',
    'id': 'Indonesian',
    'ga': 'Irish',
    'it': 'Italian',
    'ja': 'Japanese',
    'jv': 'Javanese',
    'kn': 'Kannada',
    'kk': 'Kazakh',
    'km': 'Khmer',
    'rw': 'Kinyarwanda',
    'ko': 'Korean',
    'ku': 'Kurdish',
    'ky': 'Kyrgyz',
    'lo': 'Lao',
    'la': 'Latin',
    'lv': 'Latvian',
    'lt': 'Lithuanian',
    'lb': 'Luxembourgish',
    'mk': 'Macedonian',
    'mg': 'Malagasy',
    'ms': 'Malay',
    'ml': 'Malayalam',
    'mt': 'Maltese',
    'mi': 'Maori',
    'mr': 'Marathi',
    'mn': 'Mongolian',
    'my': 'Myanmar (Burmese)',
    'ne': 'Nepali',
    'no': 'Norwegian',
    'ny': 'Nyanja (Chichewa)',
    'or': 'Odia (Oriya)',
    'ps': 'Pashto',
    'fa': 'Persian',
    'pl': 'Polish',
    'pt': 'Portuguese',
    'pa': 'Punjabi',
    'ro': 'Romanian',
    'ru': 'Russian',
    'sm': 'Samoan',
    'gd': 'Scottish Gaelic',
    'sr': 'Serbian',
    'st': 'Sesotho',
    'sn': 'Shona',
    'sd': 'Sindhi',
    'si': 'Sinhala (Sinhalese)',
    'sk': 'Slovak',
    'sl': 'Slovenian',
    'so': 'Somali',
    'es': 'Spanish',
    'su': 'Sundanese',
    'sw': 'Swahili',
    'sv': 'Swedish',
    'tl': 'Tagalog (Filipino)',
    'tg': 'Tajik',
    'ta': 'Tamil',
    'tt': 'Tatar',
    'te': 'Telugu',
    'th': 'Thai',
    'tr': 'Turkish',
    'tk': 'Turkmen',
    'uk': 'Ukrainian',
    'ur': 'Urdu',
    'ug': 'Uyghur',
    'uz': 'Uzbek',
    'vi': 'Vietnamese',
    'cy': 'Welsh',
    'xh': 'Xhosa',
    'yi': 'Yiddish',
    'yo': 'Yoruba',
    'zu': 'Zulu'
}

#function to translate the word into given word
def changeLang(text="type", giveSource="en", giveDestini="hi"):
    translator = GoogleTranslator(source=giveSource, target=giveDestini)
    return translator.translate(text)

#function to get the data from all the feilds
def getData():
    getSource = comboSource.get()  # Human-readable source language
    getDestini = comboDestini.get()  # Human-readable destination language
    getSrcMsg = sourceText.get(1.0, END).strip()  # Removes trailing new line
    
    if not getSrcMsg:
        sourceDesti.delete(1.0, END)
        sourceDesti.insert(END, "Please enter text to translate.")
        return

    # Get the language codes from custom_languages
    source_code = next((code for code, name in custom_languages.items() if name == getSource), None)
    dest_code = next((code for code, name in custom_languages.items() if name == getDestini), None)
    
    if not source_code or not dest_code:
        sourceDesti.delete(1.0, END)
        sourceDesti.insert(END, "Please select valid languages.")
        return

    try:
        # Call the translator with language codes
        TranslateWord = changeLang(text=getSrcMsg, giveSource=source_code, giveDestini=dest_code)
        sourceDesti.delete(1.0, END)
        sourceDesti.insert(END, TranslateWord)
    except Exception as e:
        sourceDesti.delete(1.0, END)
        sourceDesti.insert(END, f"Error: {str(e)}")
    

#creating the object of tkinter for the main frame
root=tk.Tk()
root.title("Translator")#title of the frame 
root.geometry("500x800+500+50")#dimension of the frame
root.minsize(500,800)#frame size cannot be less then this value
root.resizable(True, True)#can be resized from both x-axis and y-axis 
root.config(bg='white')#sets the background colour of the form

#creating a toggle button function
def toggle_mode():
    if root["bg"] == "white":
        root.config(bg="black")
        headingLbl.config(bg="black", fg="white")
        sorceLabel.config(bg="black", fg="#9ACD32")
        DestiLabel.config(bg="black", fg="#9ACD32")
        sourceText.config(bg="gray", fg="white", insertbackground="white")
        sourceDesti.config(bg="gray", fg="white", insertbackground="white")
        toggle_button.config(text="☀️", bg="gray", fg="white")
        buttonTans.config(bg="white", fg="grey")
    else:
        root.config(bg="white")
        headingLbl.config(bg="white", fg="blue")
        sorceLabel.config(bg="white", fg="black")
        DestiLabel.config(bg="white", fg="black")
        sourceText.config(bg="white", fg="black", insertbackground="black")
        sourceDesti.config(bg="white", fg="black", insertbackground="black")
        toggle_button.config(text="🌙", bg="lightgray", fg="black")
        buttonTans.config(bg="grey", fg="white")

#making the heading at top of the frame 
headingLbl=tk.Label(root,text="Translator",font=("Algerian",30,"bold"),fg='blue',bg="white")
headingLbl.pack(pady=5)

#creating the light and dark button
toggle_button = tk.Button(root, text="🌙", command=toggle_mode, bg="lightgray", fg="black",width=5,font=("Arial", 12),relief=RAISED)
toggle_button.place(relx=1.0, rely=0.0,x=-15,y=50, anchor="ne") 

#creating the sourcelabel
sorceLabel=tk.Label(root,text="Sorce Text",font=("Algerian",15,"bold"),fg="black",bg="white")
sorceLabel.pack(side="top", anchor="w", padx=10, pady=5)

#a frame is created below the heading with resizeable event
frame = tk.Frame(root,height=120)
frame.pack( fill="x",padx=10,pady=5) 

#A text box is created and placed inside the frame 
sourceText=Text(frame,font=("Arial",20,"bold"),wrap=WORD,height=6,bd=5,relief="ridge")#height is given in lines and not in pixels
sourceText.pack( fill="x",expand=True)

langList=list(custom_languages.values())

#creating a combobox or a dropdown menu
comboSource=ttk.Combobox(root,values=langList,height=10,width=20,font=("Arial",10,"bold"))
comboSource.place(x=20, y=355,height=30)
comboSource.set("English")

#creating a button to translate
buttonTans=Button(root,text="Convert",relief="groove",bg='grey',fg='white',font=("Arial",8,"bold"),command=getData)
buttonTans.place(x=200,y=355,height=30,width=80)

# Place comboDestini to the right of buttonTans
comboDestini = ttk.Combobox(root, value=langList, height=10, width=20,font=("Arial",10,"bold"))
comboDestini.place(x=320, y=355,height=30)  # Adjust as needed
comboDestini.set("Hindi")


#Creating source label
DestiLabel=tk.Label(root,text="Destination Text",font=("Algerian",15,"bold"),fg="black",bg="white")
DestiLabel.place(x=10, y=405)

frame1 = tk.Frame(root,height=120)
frame1.pack( fill="x",padx=10,pady=130)

#creating a textbox to print the translated text
sourceDesti=Text(frame1,font=("Arial",20,"bold"),wrap=WORD,height=6,bd=5,relief="ridge")#height is given in lines and not in pixels
sourceDesti.pack( fill="x",expand=True,pady=5,padx=5)

#importing an image and resii=zing it according to our need 
# Load and resize the speaker icon
# Get the directory where the script or EXE is located
base_dir = os.path.dirname(os.path.abspath(__file__))

# Path to the image (in the same folder as the script/EXE)
image_path = os.path.join(base_dir, "speaker-filled-audio-tool.png") # Replace with your image path
original_image = Image.open(image_path)
resized_image = original_image.resize((35, 35))  # Adjust size (width, height)
speaker_icon = ImageTk.PhotoImage(resized_image)

#creating a speaker button

# Button with a "speaker" icon
SpeakerButton = tk.Button(root, image=speaker_icon,relief=RAISED,command=speak_Finaltext)
SpeakerButton.place(x=395,y=680,height=35,width=70)
root.mainloop()