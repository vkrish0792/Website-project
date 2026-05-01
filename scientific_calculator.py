import math
import tkinter as tk
from tkinter import messagebox
import re

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#2c3e50")
        
        self.angle_mode = "deg"  # degrees or radians
        self.expression = ""
        
        self.create_widgets()
        
    def create_widgets(self):
        # Display Frame
        display_frame = tk.Frame(self.root, bg="#34495e", height=80)
        display_frame.pack(fill=tk.BOTH, padx=10, pady=10)
        
        # Mode Label
        self.mode_label = tk.Label(display_frame, text="Mode: DEG", 
                                   bg="#34495e", fg="#ecf0f1", font=("Arial", 10))
        self.mode_label.pack(anchor="ne", padx=10, pady=5)
        
        # Display
        self.display = tk.Entry(display_frame, font=("Arial", 24), 
                               justify="right", bg="#2c3e50", fg="#ecf0f1",
                               borderwidth=0)
        self.display.pack(fill=tk.BOTH, padx=10, pady=10, ipady=10)
        self.display.insert(0, "0")
        
        # Buttons Frame
        buttons_frame = tk.Frame(self.root, bg="#2c3e50")
        buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Button layout
        buttons = [
            # Row 1
            [("AC", "#e74c3c"), ("DEL", "#e67e22"), ("(", "#3498db"), (")", "#3498db"), ("π", "#9b59b6")],
            # Row 2
            [("sin", "#1abc9c"), ("cos", "#1abc9c"), ("tan", "#1abc9c"), ("√", "#16a085"), ("x²", "#16a085")],
            # Row 3
            [("log", "#d35400"), ("ln", "#d35400"), ("e", "#27ae60"), ("°/rad", "#f39c12"), ("!", "#f39c12")],
            # Row 4
            [("7", "#34495e"), ("8", "#34495e"), ("9", "#34495e"), ("/", "#3498db"), ("×", "#3498db")],
            # Row 5
            [("4", "#34495e"), ("5", "#34495e"), ("6", "#34495e"), ("-", "#3498db"), ("x^y", "#9b59b6")],
            # Row 6
            [("1", "#34495e"), ("2", "#34495e"), ("3", "#34495e"), ("+", "#3498db"), ("=", "#2ecc71")],
            # Row 7
            [("0", "#34495e"), (".", "#34495e"), ("±", "#e74c3c")]
        ]
        
        for row_idx, row in enumerate(buttons):
            row_frame = tk.Frame(buttons_frame, bg="#2c3e50")
            row_frame.pack(fill=tk.BOTH, expand=True)
            
            for col_idx, (text, color) in enumerate(row):
                btn = tk.Button(row_frame, text=text, font=("Arial", 12, "bold"),
                               bg=color, fg="white", activebackground="#1a252f",
                               command=lambda t=text: self.on_button_click(t),
                               relief=tk.FLAT, bd=0)
                
                if text == "0":
                    btn.grid(row=row_idx, column=col_idx, sticky="nsew", padx=2, pady=2, columnspan=2)
                else:
                    btn.grid(row=row_idx, column=col_idx, sticky="nsew", padx=2, pady=2)
                
            for i in range(len(row)):
                row_frame.grid_columnconfigure(i, weight=1)
            row_frame.grid_rowconfigure(row_idx, weight=1)
    
    def on_button_click(self, char):
        current = self.display.get()
        
        if char == "AC":
            self.display.delete(0, tk.END)
            self.display.insert(0, "0")
            self.expression = ""
            
        elif char == "DEL":
            if current != "0":
                self.display.delete(len(current) - 1)
                if self.display.get() == "":
                    self.display.insert(0, "0")
            
        elif char == "=":
            self.calculate_expression()
            
        elif char == "°/rad":
            self.toggle_angle_mode()
            
        elif char == "sin":
            self.apply_trigonometric("sin")
            
        elif char == "cos":
            self.apply_trigonometric("cos")
            
        elif char == "tan":
            self.apply_trigonometric("tan")
            
        elif char == "log":
            self.apply_function("log10")
            
        elif char == "ln":
            self.apply_function("log")
            
        elif char == "√":
            self.apply_function("sqrt")
            
        elif char == "x²":
            self.apply_function("square")
            
        elif char == "!":
            self.apply_function("factorial")
            
        elif char == "π":
            if current == "0":
                self.display.delete(0, tk.END)
                self.display.insert(0, str(math.pi))
            else:
                self.display.insert(tk.END, f"*{math.pi}")
            
        elif char == "e":
            if current == "0":
                self.display.delete(0, tk.END)
                self.display.insert(0, str(math.e))
            else:
                self.display.insert(tk.END, f"*{math.e}")
            
        elif char == "±":
            try:
                num = float(current)
                self.display.delete(0, tk.END)
                self.display.insert(0, str(-num))
            except ValueError:
                messagebox.showerror("Error", "Invalid number")
            
        elif char == "x^y":
            self.display.insert(tk.END, "**")
            
        elif char == "×":
            self.display.insert(tk.END, "*")
            
        elif char == "÷":
            self.display.insert(tk.END, "/")
            
        else:
            if current == "0" and char not in [".", "("]:
                self.display.delete(0, tk.END)
                self.display.insert(0, char)
            else:
                self.display.insert(tk.END, char)
    
    def toggle_angle_mode(self):
        self.angle_mode = "rad" if self.angle_mode == "deg" else "deg"
        self.mode_label.config(text=f"Mode: {self.angle_mode.upper()}")
    
    def apply_trigonometric(self, func):
        try:
            value = float(self.display.get())
            
            if self.angle_mode == "deg":
                value = math.radians(value)
            
            if func == "sin":
                result = math.sin(value)
            elif func == "cos":
                result = math.cos(value)
            elif func == "tan":
                result = math.tan(value)
            
            self.display.delete(0, tk.END)
            self.display.insert(0, str(round(result, 10)))
        except ValueError:
            messagebox.showerror("Error", "Invalid number")
    
    def apply_function(self, func):
        try:
            value = float(self.display.get())
            
            if func == "sqrt":
                result = math.sqrt(value)
            elif func == "log10":
                if value <= 0:
                    messagebox.showerror("Error", "Log of non-positive number")
                    return
                result = math.log10(value)
            elif func == "log":
                if value <= 0:
                    messagebox.showerror("Error", "Ln of non-positive number")
                    return
                result = math.log(value)
            elif func == "square":
                result = value ** 2
            elif func == "factorial":
                if value < 0 or value != int(value):
                    messagebox.showerror("Error", "Factorial of non-positive/non-integer")
                    return
                result = math.factorial(int(value))
            
            self.display.delete(0, tk.END)
            self.display.insert(0, str(round(result, 10)))
        except ValueError:
            messagebox.showerror("Error", "Invalid number")
    
    def calculate_expression(self):
        try:
            expression = self.display.get()
            
            # Replace mathematical constants and functions
            expression = expression.replace("√", "math.sqrt")
            expression = expression.replace("π", str(math.pi))
            expression = expression.replace("e", str(math.e))
            expression = expression.replace("log", "math.log10")
            expression = expression.replace("ln", "math.log")
            
            result = eval(expression, {"__builtins__": {}, "math": math})
            
            self.display.delete(0, tk.END)
            self.display.insert(0, str(round(result, 10)))
        except Exception as e:
            messagebox.showerror("Error", f"Invalid expression: {str(e)}")


def main():
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
