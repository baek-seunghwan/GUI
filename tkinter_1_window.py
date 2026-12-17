from tkinter import *

win = Tk()
win.geometry("300x100")
win.title("창 만들기")

btn = Button(win, text="버튼")
btn.pack()

win.mainloop()