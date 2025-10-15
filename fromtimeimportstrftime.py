from time import strftime
from tkinter import *
from tkinter.ttk import *

windows11 = []
window = Tk()
window.title("virus")
window.geometry("1x1")

for i in range(10):
    x = "window"+str(i)
    x = Tk()
    x.title()
    x.geometry("400x100")

    time2 = Label(x, text = "")
    time2.pack()

    def time3():
        time4 = strftime("%H:%M:%S %A %B %Y")
        time2.config(text = time4)
        time2.after(999, time3)

    time3()
    x.mainloop()
window.mainloop()

