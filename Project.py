from tkinter import *

root=Tk()
root.title('Length Converter')
root.geometry('400x400')

name_lbl=Label(root, text='Enter your name', fg='white', bg="#1BE25D")
name_lbl.place(x=20, y=20) 

name_entry = Entry(root)
name_entry.place(x=150, y=20)

lbl1=Label(root, text='Enter length in inches', fg='white', bg="#1BE25D")
lbl1.place(x=20, y=60)

inches_entry = Entry(root) #
inches_entry.place(x=150, y=60) 

textbox = Text(root, bg="#BEBEBE", fg="black", width=40, height=5)
textbox.place(x=20, y=250)

def converter():
    try:
        name = name_entry.get()
        inches = float(inches_entry.get()) 
        cm = inches * 2.54

        greet = f"Hey {name}\n"
        message = f"The length in cm is: {cm:.2f}!\n"

        textbox.delete("1.0", END)
        textbox.insert(END, greet)
        textbox.insert(END, message)
    except ValueError:
        textbox.insert(END, "Please enter a valid number!\n")

btn = Button(root, text="Find out!", command=converter, bg="red")
btn.place(x=130, y=210)

root.mainloop()
