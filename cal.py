import tkinter as tk

# Function to update expression
def press(num):
    global expression
    expression = expression + str(num)
    equation.set(expression)

# Function to evaluate final expression
def equalpress():
    try:
        global expression
        total = str(eval(expression))   # eval evaluates string expression
        equation.set(total)
        expression = total
    except:
        equation.set(" error ")
        expression = ""

# Function to clear the entry
def clear():
    global expression
    expression = ""
    equation.set("")

# main driver code
if __name__ == "__main__":
    gui = tk.Tk()
    gui.configure(background="lightgrey")
    gui.title("Simple Calculator")
    gui.geometry("300x400")

    expression = ""
    equation = tk.StringVar()

    # Entry field
    expression_field = tk.Entry(gui, textvariable=equation, font=('Arial', 18), justify='right')
    expression_field.grid(columnspan=4, ipadx=8, ipady=8, padx=5, pady=5)

    # Buttons layout
    buttons = [
        ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
        ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
        ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
        ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
    ]

    for (text, row, col) in buttons:
        if text == "=":
            tk.Button(gui, text=text, fg="white", bg="green",
                      command=equalpress, height=2, width=6).grid(row=row, column=col, padx=5, pady=5)
        else:
            tk.Button(gui, text=text, fg="black", bg="lightblue",
                      command=lambda t=text: press(t), height=2, width=6).grid(row=row, column=col, padx=5, pady=5)

    # Clear button
    tk.Button(gui, text='C', fg="white", bg="red",
              command=clear, height=2, width=26).grid(row=5, column=0, columnspan=4, padx=5, pady=5)

    gui.mainloop()
