from tkinter import *

root=Tk()
root.title('Event Handlers')
root.geometry('100x100')

def handle_keypress(event):
    """Print the character associated to the key pressed."""
    print(event.char())

root.bind('<Key>',handle_keypress)

def handle_click(event):
    print("\n The button was pressed")

button=Button(text='Click me')

button.pack()

button.bind('<Button-1>',handle_click)

root.mainloop()

