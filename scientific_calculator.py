import tkinter as tk
import math

# Create main window
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("360x520")
root.resizable(False, False)

# Entry widget
entry = tk.Entry(root, font=("Arial", 22), borderwidth=2,
                 relief="solid", justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# Insert value
def button_click(value):
    entry.insert(tk.END, value)

# Clear entry
def clear():
    entry.delete(0, tk.END)

# Backspace
def backspace():
    entry.delete(len(entry.get()) - 1, tk.END)

# Calculate result
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Scientific functions
def sin():
    entry.insert(tk.END, math.sin(math.radians(float(entry.get()))))

def cos():
    entry.insert(tk.END, math.cos(math.radians(float(entry.get()))))

def tan():
    entry.insert(tk.END, math.tan(math.radians(float(entry.get()))))

def log():
    entry.insert(tk.END, math.log10(float(entry.get())))

def sqrt():
    entry.insert(tk.END, math.sqrt(float(entry.get())))

def square():
    entry.insert(tk.END, "**2")

def pi():
    entry.insert(tk.END, str(math.pi))

# Frame for buttons
frame = tk.Frame(root)
frame.pack(expand=True, fill="both")

buttons = [
    ('7', '8', '9', '/', 'sin'),
    ('4', '5', '6', '*', 'cos'),
    ('1', '2', '3', '-', 'tan'),
    ('0', '.', '=', '+', 'log'),
    ('π', '√', 'x²', '⌫', 'C')
]

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")

    for btn in row:
        if btn == '=':
            b = tk.Button(row_frame, text=btn, font=("Arial", 16),
                          command=calculate)
        elif btn == 'C':
            b = tk.Button(row_frame, text=btn, font=("Arial", 16),
                          command=clear)
        elif btn == '⌫':
            b = tk.Button(row_frame, text=btn, font=("Arial", 16),
                          command=backspace)
        elif btn == 'sin':
            b = tk.Button(row_frame, text=btn, font=("Arial", 16),
                          command=sin)
        elif btn == 'cos':
            b = tk.Button(row_frame, text=btn, font=("Arial", 16),
                          command=cos)
        elif btn == 'tan':
            b = tk.Button(row_frame, text=btn, font=("Arial", 16),
                          command=tan)
        elif btn == 'log':
            b = tk.Button(row_frame, text=btn, font=("Arial", 16),
                          command=log)
        elif btn == '√':
            b = tk.Button(row_frame, text=btn, font=("Arial", 16),
                          command=sqrt)
        elif btn == 'x²':
            b = tk.Button(row_frame, text=btn, font=("Arial", 16),
                          command=square)
        elif btn == 'π':
            b = tk.Button(row_frame, text=btn, font=("Arial", 16),
                          command=pi)
        else:
            b = tk.Button(row_frame, text=btn, font=("Arial", 16),
                          command=lambda x=btn: button_click(x))

        b.pack(side="left", expand=True, fill="both", padx=3, pady=3)

# Run application
root.mainloop()
