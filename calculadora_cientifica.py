import tkinter as tk
import math

list_teclas = [
    '(', ')', 'sin', 'cos', 'tan',
    '√', 'x²', 'xʸ', 'log', 'ln',
    '7', '8', '9', '/', 'C',
    '4', '5', '6', '*', 'n!',
    '1', '2', '3', '-', 'π',
    '0', '.', '=', '+', 'e'
]

Fx_math = {
    "cosd": lambda x: math.cos(math.radians(x)),
    "sind": lambda x: math.sin(math.radians(x)),
    "tand": lambda x: math.tan(math.radians(x)),
    "cos": math.cos, "tan": math.tan, "sin": math.sin, 
    "log": math.log10, "sqrt": math.sqrt, "ln": math.log,
    "e": math.e, "factorial": math.factorial, "pi": math.pi,
}

def click_boton(oper):
    texto_actual = pantalla_resultado.get()

    if oper == '=':
        try:
            resultado = eval(texto_actual, {"__builtins__": None}, Fx_math)
            pantalla_resultado.delete(0, tk.END)
            pantalla_resultado.insert(tk.END, str(resultado))
        except Exception as e:
            pantalla_resultado.delete(0, tk.END)
            pantalla_resultado.insert(tk.END, "Error")
    elif oper == 'C':
        pantalla_resultado.delete(0, tk.END)
        resultado = 0
    elif oper in ['sin', 'cos', 'tan', '√', 'log', 'ln', 'n!']:
        if oper == 'sin':
            pantalla_resultado.insert(tk.END, "sind(")
        elif oper == 'cos':
            pantalla_resultado.insert(tk.END, "cosd(")
        elif oper == 'tan':
            pantalla_resultado.insert(tk.END, "tand(")
        elif oper == '√':
            pantalla_resultado.insert(tk.END, "sqrt(")
        elif oper == 'log':
            pantalla_resultado.insert(tk.END, "log(")
        elif oper == 'ln':
            pantalla_resultado.insert(tk.END, "ln(")
        elif oper == 'n!':
            pantalla_resultado.insert(tk.END, "factorial(")
    elif oper == 'x²':
        pantalla_resultado.insert(tk.END, "**2")
    elif oper == 'xʸ':
        pantalla_resultado.insert(tk.END, "**")
    elif oper == 'π':
        pantalla_resultado.insert(tk.END, "pi")
    elif oper == 'e':
        pantalla_resultado.insert(tk.END, "e")
    else:
        pantalla_resultado.insert(tk.END, oper)

calc = tk.Tk()
calc.title("Calculadora Científica")
calc.geometry("400x600")
calc.configure(bg="black")
calc.grid_rowconfigure(0, weight=1)
calc.grid_rowconfigure(1, weight=1)
calc.grid_rowconfigure(2, weight=1)
calc.grid_rowconfigure(3, weight=1)
calc.grid_rowconfigure(4, weight=1)
calc.grid_rowconfigure(5, weight=1)
calc.grid_rowconfigure(6, weight=1)
calc.grid_columnconfigure(0, weight=1)
calc.grid_columnconfigure(1, weight=1)
calc.grid_columnconfigure(2, weight=1)
calc.grid_columnconfigure(3, weight=1)
calc.grid_columnconfigure(4, weight=1)

pantalla_resultado = tk.Entry(calc, font=("Comic Sans", 24), bd=10, justify="right", 
                    bg="black", fg="white", insertbackground="white")
pantalla_resultado.grid(row=0, column=0, columnspan=5, sticky="nsew", padx=10, pady=10)

num_columna = 0
num_fila = 1
for text_boton in list_teclas:
    boton = tk.Button(calc, text=text_boton, font=("Comic Sans", 20), 
                      command=lambda b=text_boton: click_boton(b),
                      activebackground="gray30", activeforeground="white",
                      bg="gray20", fg="white")
    boton.grid(row=num_fila, column=num_columna, sticky="nsew", pady=5, padx=5)
    
    num_columna += 1
    if num_columna > 4:
        num_columna = 0
        num_fila += 1

calc.mainloop()