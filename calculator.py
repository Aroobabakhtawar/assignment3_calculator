import tkinter as tk

expression = ""

def press(key):
    global expression
    if key == "C":
        expression = ""
    elif key == "CE":
        expression = ""
    elif key == "⌫":
        expression = expression[:-1]
    elif key == "±":
        if expression.startswith("-"):
            expression = expression[1:]
        elif expression:
            expression = "-" + expression
    elif key == "%":
        try:
            expression = str(eval(expression) / 100)
        except:
            expression = "Error"
    elif key == "=":
        try:
            result = eval(expression.replace("×", "*").replace("÷", "/"))
            expression = str(result)
        except ZeroDivisionError:
            expression = "Cannot divide by zero"
        except:
            expression = "Error"
    else:
        if expression in ("Error", "Cannot divide by zero"):
            expression = ""
        expression += key
    display.config(text=expression if expression else "0")

window = tk.Tk()
window.title("Calculator")
window.geometry("320x480")
window.resizable(False, False)

display = tk.Label(window, text="0", font=("Arial", 32, "bold"),
                   bg="black", fg="white", anchor="e", padx=10)
display.pack(fill="both", ipady=30)

buttons = [
    ["%", "CE", "C", "⌫"],
    ["7", "8", "9", "÷"],
    ["4", "5", "6", "×"],
    ["1", "2", "3", "-"],
    ["±", "0", ".", "+"],
]

for row in buttons:
    frame = tk.Frame(window)
    frame.pack(expand=True, fill="both")
    for key in row:
        color = "#1e90ff" if key in "÷×-+" else "#f0f0f0"
        if key == "C":
            color = "#ffc0cb"
        btn = tk.Button(frame, text=key, font=("Arial", 18),
                        bg=color, command=lambda k=key: press(k))
        btn.pack(side="left", expand=True, fill="both", padx=2, pady=2)

equal_btn = tk.Button(window, text="=", font=("Arial", 20, "bold"),
                      bg="#1e90ff", fg="white", command=lambda: press("="))
equal_btn.pack(fill="both", ipady=10, padx=2, pady=2)

window.mainloop()