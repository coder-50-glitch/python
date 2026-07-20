from tkinter import *
window =Tk()
window.title("Demo")
window.geometry('500x500')
window.mainloop()
lebel = Label(text="Welcome to my Tutorial",bg="black", height = 1, width = 300, fg="red")
name=Entry()
def disp():
    name=name.get()
    msg="wel come to Xcellence"
    greet="Hello " +namec+"\n"
    text_box.insert(END,greet)
    text_box.insert(END,msg)
    text_box.insert(END, date.today())
lebel.pack()