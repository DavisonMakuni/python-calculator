# gui_calculator.py

import tkinter as tk

def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Window
window = tk.Tk()
window.title("Calculator")
window.geometry("300x400")

# Display
entry = tk.Entry(window, font=("Arial", 20), justify="right")
entry.pack(fill="both", padx=10, pady=10)

# Buttons
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

frame = tk.Frame(window)
frame.pack()

row = 0
col = 0

for button in buttons:
    if button == "=":
        cmd = calculate
    else:
        cmd = lambda x=button: click(x)

    tk.Button(
        frame,
        text=button,
        width=6,
        height=3,
        command=cmd
    ).grid(row=row, column=col)

    col += 1
    if col > 3:
        col = 0
        row += 1

# Clear button
tk.Button(
    window,
    text="Clear",
    font=("Arial", 12),
    command=clear
).pack(fill="x", padx=10, pady=10)

window.mainloop()