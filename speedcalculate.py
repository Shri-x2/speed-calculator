from tkinter import *
from tkinter.ttk import*
from messagebox import *
screen = Tk()
screen.title("Speed calculator")
screen.geometry("700x600")
screen.resizable(True, True)
screen.attributes("-toolwindow", True)
screen.configure(bg="lightblue", border = "10", borderwidth = 5, relief = "ridge")

Label(screen, text = "Speed calculator", font = "Arial 20 bold").grid(pady = 20, row = 0, column = 1)
Label(screen, text = "Time: ").grid(pady = 20, row = 1, column = 0)
Label(screen, text = "Distance: ").grid(pady = 20, row = 2, column = 0)
e1 = Entry(screen)
e1.grid(pady = 20, row = 1, column = 1)
e2 = Entry(screen)
e2.grid(pady = 20, row = 2, column = 1)
timevar = StringVar()
distvar = DoubleVar()
tunit = ["sec", "min", "hr"]
timecombo = Combobox(screen, textvariable=timevar, values = tunit)
timecombo.grid(pady = 20, row = 1, column = 2)
distcombo = Combobox(screen, textvariable=distvar, values = ["m", "km", "mi"])
distcombo.grid(pady = 20, row = 2, column = 2)
Button(screen, text="Calculate").grid(pady = 20, row = 3, column = 1)
screen.mainloop()