import tkinter as tk
from tkinter import messagebox


class Calculator:
    
    def __init__(self):

        self.root = tk.Tk()
        self.root.title(' Calculator ')
        self.root.geometry('400x740')
        self.root.resizable( False, False)

        self.buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3)
        ]

    def __set_up_display(self):
        self.display = tk.Entry(self.root, font=("Arial", 24), borderwidth=2, relief="ridge", justify="right")  # creates the entry widget for input and result
        self.display.grid(row=0, column=0, columnspan=4, padx=8, pady=12, ipady=8) 

    def _insert_to_display(self,char):
        """ Insert a character (digit/operator) to the display. """
        self.display.insert(tk.END, str(char))       # Insert character at the end of the current text

    def clear_display(self):
        """Clear the display."""
        self.display.delete(0, tk.END)               # Delete all text from the display

    def backspace(self):
        """Remove the last character from the display."""
        current = self.display.get()                 # Read current text from the display
        if current:
            self.display.delete(len(current)-1, tk.END)

    def calculate(self):
        """Evaluate the expression in the display and show the result."""
        expr = self.display.get()
        try:
            result = eval(expr)                 # Evaluate the expression string
            self.clear_display()
            self._insert_to_display(result)
        except ZeroDivisionError:
            messagebox.showerror("Error", "Division by zero is not allowed.")  # Show error popup
            self.clear_display()
        except Exception:
            messagebox.showerror("Error", "Invalid expression")  # General parse/eval error
            self.clear_display()

    def _setup_buttons(self):
        for (text, row, col) in self.buttons:
            if text == '=':
                btn = tk.Button(self.root, text=text, font=("Arial", 18), width=4, height=2, bg="#4CAF50", fg="white", command=self.calculate)
                btn.grid(row=row, column=col, padx=6, pady=6) # '=' button evaluates expression
            else:
                btn = tk.Button(self.root, text=text, font=("Arial", 18), width=4, height=2, command=lambda t=text: self._insert_to_display(t))
                btn.grid(row=row, column=col, padx=6, pady=6) # Other buttons append their text to display

        # Special function buttons: Clear and Backspace 
        clear_btn = tk.Button(self.root, text='C', font=("Arial", 18), width=9, height=2, bg="#f44336", fg="white", command=self.clear_display)
        clear_btn.grid(row=5, column=0, columnspan=2, padx=6, pady=8) # Clear button spans two columns

        back_btn = tk.Button(self.root, text='⌫', font=("Arial", 18), width=9, height=2, command=self.backspace)
        back_btn.grid(row=5, column=2, columnspan=2, padx=6, pady=8)  # Backspace button spans the other two columns

    def __on_key(self,event):
        """Handle key presses."""
        key = event.char                    # The typed character
        if key.isdigit() or key in '.+-*/':
            self.__insert_to_display(key)          # Append digits and allowed operators
        elif key == '\r':                   # Enter key pressed
            self.calculate()
        elif event.keysym == 'BackSpace':   # Backspace key pressed
            self.backspace()
       
    def run(self):
        self.__set_up_display()               # Set up the display entry
        self._setup_buttons()                 # Set up all buttons
        self.root.bind("<Key>", self.__on_key)                    # Enable keyboard input handling
#       Start the GUI event loop
        self.root.mainloop()   