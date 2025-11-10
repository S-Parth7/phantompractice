from guiexample import Calculator
import tkinter as tk
import math
from tkinter import messagebox

class ScientificCalculator(Calculator):
    def __init__(self):
        super().__init__()
        self.root.title(' Scientific Calculator ')
  
        self.buttons.extend([
            ('sin(', 6, 0), ('cos(', 6, 1), ('tan(', 6, 2), ('^', 6, 3),
            ('log(', 7, 0), ('ln(', 7, 1), ('√(', 7, 2), ('(', 7, 3),
            (')', 8, 0), ('π', 8, 1), ('e', 8, 2), ('C', 8, 3)
        ])

    def calculate(self):
        """Evaluate the expression in the display and show the result."""
        expr = self.display.get()
        try:
            expr = expr.replace('sin', 'math.sin')
            expr = expr.replace('cos', 'math.cos')
            expr = expr.replace('tan', 'math.tan')
            expr = expr.replace('log', 'math.log10')
            expr = expr.replace('ln', 'math.log')
            expr = expr.replace('√', 'math.sqrt')
            expr = expr.replace('π', str(math.pi))
            expr = expr.replace('e', str(math.e))
            expr = expr.replace('^', '**')

            result = eval(expr)
            self.clear_display()
            self._insert_to_display(result)
        except ZeroDivisionError:
            tk.messagebox.showerror("Error", "Division by zero is not allowed.")
            self.clear_display()
        except Exception:
            tk.messagebox.showerror("Error", "Invalid expression")
            self.clear_display()