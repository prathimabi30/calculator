import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("320x420")
root.resizable(False, False)

# Entry widget to display calculations
entry = tk.Entry(root, font=("Arial", 24), borderwidth=2, relief="solid", justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# Function to insert values
def button_click(value):
    entry.insert(tk.END, value)

# Function to clear entry
def clear():
    entry.delete(0, tk.END)

# Function to calculate result
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Button layout
buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('0', '.', '=', '+')
]

frame = tk.Frame(root)
frame.pack()

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")
    for btn in row:
        if btn == '=':
            b = tk.Button(row_frame, text=btn, font=("Arial", 18),
                          command=calculate)
        else:
            b = tk.Button(row_frame, text=btn, font=("Arial", 18),
                          command=lambda x=btn: button_click(x))
        b.pack(side="left", expand=True, fill="both", padx=3, pady=3)

# Clear button
clear_btn = tk.Button(root, text="C", font=("Arial", 18), command=clear)
clear_btn.pack(fill="both", padx=10, pady=5)

# Run application
root.mainloop()