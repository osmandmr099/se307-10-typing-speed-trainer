import texts
import screen

# I get the text list from the file, Sentences is written by Ai
text_list = texts.read_texts("MyEnglishSentences.txt")

# I keep the text and the letters i typed here
text = ""
typed = ""

# I choose a new text and clean the old letter
def new_text():
    global text, typed
    text = texts.pick_text(text_list)
    typed = ""
    screen.show_typing(text, typed)


# this runs every time i press a key
def pressed_key(key):
    global typed
    if key.keysym == "BackSpace":
        # I delete the last letter
        typed = typed[:-1] if typed else ""
    elif key.char and key.char.isprintable():
        if len(typed) < len(text):
            # I add the new letter
            typed += key.char
    screen.show_typing(text, typed)


# I connect button and the keyboard to my function
screen.on_click("new", new_text)
screen.window.bind("<Key>", pressed_key)

# i show the first txt and open the window
new_text()
screen.window.mainloop()
