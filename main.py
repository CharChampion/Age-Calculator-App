import tkinter as tk
from tkinter import messagebox
from datetime import date
def calculator():
    name = str(e1.get())
    dobyear = int(e2.get())
    dobmonth = int(e3.get())
    dobday = int(e4.get())
    today = date.today()
    years = today.year - dobyear
    if today.month < dobmonth or (today.month == dobmonth and today.day < dobday):
        years -= 1
    if years == 1:
        alternate_response = tk.Label(frame, text = f"Hello {name}, you are {years} year old.")
        alternate_response.pack(padx = 10, pady = 10)
    else:
        response = tk.Label(frame, text = f"Hello {name}, you are {years} years old.")
        response.pack(padx = 10, pady = 10)
    

    
    

window = tk.Tk()
window.title("Age Calculator App")
window.geometry("400x400")
frame = tk.Frame(master = window, bd = 3, highlightbackground = "green")
frame.pack(expand = True, fill = "both")
l1 = tk.Label(frame, text = "Enter your name:  ")
l1.pack(padx = 10, pady = 10)
e1 = tk.Entry(frame)
e1.pack(padx = 10, pady = 10)
l2 = tk.Label(frame, text = "Enter the number year of which when you were born: ")
l2.pack(padx = 10, pady = 10)
e2 = tk.Entry(frame)
e2.pack(padx = 10, pady = 10)
l3 = tk.Label(frame, text = "Enter the number month of which when you were born: ")
l3.pack(padx = 10, pady = 10)
e3 = tk.Entry(frame)
e3.pack(padx = 10, pady = 10)
l4 = tk.Label(frame, text = "Enter the number day of which when you were born: ")
l4.pack(padx = 10, pady = 10)
e4 = tk.Entry(frame)
e4.pack(padx = 10, pady = 10)
b1 = tk.Button(frame, text = "Calculate Your Age", relief = "ridge", command = calculator)
b1.pack()

window.mainloop()