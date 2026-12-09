
import tkinter as tk
import ast
import operator

# -------------------------------
# CALCULATOR LOGIC
# -------------------------------

# Allowed mathematical operations
operations = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}


def calculate_expression(node):
    """Safely calculate a mathematical expression."""

    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value

    elif isinstance(node, ast.BinOp) and type(node.op) in operations:
        left = calculate_expression(node.left)
        right = calculate_expression(node.right)

        if isinstance(node.op, ast.Pow) and abs(right) > 1000:
            raise ValueError("Exponent too large")

        return operations[type(node.op)](left, right)

    elif isinstance(node, ast.UnaryOp) and type(node.op) in operations:
        value = calculate_expression(node.operand)
        return operations[type(node.op)](value)

    else:
        raise ValueError("Invalid expression")


def evaluate(expression):
    tree = ast.parse(expression, mode="eval")
    return calculate_expression(tree.body)


# -------------------------------
# BUTTON FUNCTIONS
# -------------------------------

def button_click(value):
    current = display_var.get()

    if current == "Error":
        current = ""

    if current == "0" and value not in ["."]:
        current = ""

    display_var.set(current + value)


def clear_display():
    display_var.set("0")


def backspace():
    current = display_var.get()

    if current == "Error":
        display_var.set("0")
    elif len(current) > 1:
        display_var.set(current[:-1])
    else:
        display_var.set("0")


def calculate():
    expression = display_var.get()

    try:
        result = evaluate(expression)

        if isinstance(result, complex):
            raise ValueError("Invalid result")

        if isinstance(result, float):
            result = round(result, 10)

        display_var.set(str(result))

    except (ValueError, SyntaxError, TypeError,
            ZeroDivisionError, OverflowError):
        display_var.set("Error")


# -------------------------------
# MAIN WINDOW
# -------------------------------

root = tk.Tk()
root.title("Python Calculator")
root.geometry("350x500")
root.resizable(False, False)
root.configure(bg="#171923")

# Display
display_var = tk.StringVar(value="0")

display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 28, "bold"),
    bg="#252A3A",
    fg="white",
    bd=0,
    justify="right",
    insertbackground="white"
)

display.pack(
    padx=15,
    pady=25,
    ipady=20,
    fill="x"
)

display.configure(state="readonly")


# -------------------------------
# BUTTON LAYOUT
# -------------------------------

button_frame = tk.Frame(root, bg="#171923")
button_frame.pack(padx=10, pady=5, fill="both", expand=True)

buttons = [
    ["C", "⌫", "/", "*"],
    ["7", "8", "9", "-"],
    ["4", "5", "6", "+"],
    ["1", "2", "3", "="],
    ["0", ".", "(", ")"]
]

# Button colours
number_color = "#30364A"
operator_color = "#FF9F43"
special_color = "#E85D75"
equal_color = "#38BDF8"

for row_index, row in enumerate(buttons):

    for col_index, value in enumerate(row):

        if value == "C":
            color = special_color
            command = clear_display

        elif value == "⌫":
            color = special_color
            command = backspace

        elif value == "=":
            color = equal_color
            command = calculate

        elif value in ["/", "*", "-", "+"]:
            color = operator_color
            command = lambda v=value: button_click(v)

        else:
            color = number_color
            command = lambda v=value: button_click(v)

        btn = tk.Button(
            button_frame,
            text=value,
            font=("Arial", 18, "bold"),
            bg=color,
            fg="white",
            activebackground="#64748B",
            activeforeground="white",
            bd=0,
            cursor="hand2",
            command=command
        )

        btn.grid(
            row=row_index,
            column=col_index,
            padx=5,
            pady=5,
            sticky="nsew"
        )

# Equal button is highlighted across its row
button_frame.grid_columnconfigure(0, weight=1)
button_frame.grid_columnconfigure(1, weight=1)
button_frame.grid_columnconfigure(2, weight=1)
button_frame.grid_columnconfigure(3, weight=1)

for i in range(5):
    button_frame.grid_rowconfigure(i, weight=1)


# -------------------------------
# KEYBOARD SUPPORT
# -------------------------------

def keyboard_input(event):

    key = event.char

    if key in "0123456789.+-*/()":
        button_click(key)

    elif event.keysym == "Return":
        calculate()

    elif event.keysym == "BackSpace":
        backspace()

    elif event.keysym == "Escape":
        clear_display()

    return "break"


root.bind("<Key>", keyboard_input)

# Run calculator
root.mainloop()
