
import tkinter as tk
import math

class CalculadoraCientifica:
    def __init__(self, master):
        self.master = master
        master.title("Calculadora Científica")

        self.total = tk.StringVar()
        self.entrada = tk.Entry(master, textvariable=self.total, font=('Arial', 18), bd=10, insertwidth=4, width=25, justify='right')
        self.entrada.grid(row=0, column=0, columnspan=5)
        self.entrada.focus_set()

        botones = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
            ('sin', 1, 4), ('cos', 2, 4), ('tan', 3, 4), ('sqrt', 4, 4),
            ('C', 5, 0), ('(', 5, 1), (')', 5, 2), ('pi', 5, 3), ('^', 5, 4)
        ]

        for (texto, fila, columna) in botones:
            if texto == '=':
                btn = tk.Button(master, text=texto, padx=20, pady=20, font=('Arial', 14), command=self.calcular)
            elif texto == 'C':
                btn = tk.Button(master, text=texto, padx=20, pady=20, font=('Arial', 14), command=self.limpiar)
            else:
                btn = tk.Button(master, text=texto, padx=20, pady=20, font=('Arial', 14), command=lambda t=texto: self.agregar_a_entrada(t))
            btn.grid(row=fila, column=columna, sticky="nsew")

        master.grid_rowconfigure(1, weight=1)
        master.grid_rowconfigure(2, weight=1)
        master.grid_rowconfigure(3, weight=1)
        master.grid_rowconfigure(4, weight=1)
        master.grid_rowconfigure(5, weight=1)
        master.grid_columnconfigure(0, weight=1)
        master.grid_columnconfigure(1, weight=1)
        master.grid_columnconfigure(2, weight=1)
        master.grid_columnconfigure(3, weight=1)
        master.grid_columnconfigure(4, weight=1)

    def agregar_a_entrada(self, valor):
        if valor == 'pi':
            self.entrada.insert(tk.END, str(math.pi))
        else:
            self.entrada.insert(tk.END, valor)

    def limpiar(self):
        self.entrada.delete(0, tk.END)

    def calcular(self):
        try:
            expresion = self.total.get()
            expresion = expresion.replace('^', '**')
            expresion = self.reemplazar_funciones_trig(expresion)
            resultado = eval(expresion)
            self.total.set(resultado)
        except Exception as e:
            self.total.set("Error")

    def reemplazar_funciones_trig(self, expresion):
        expresion = expresion.replace('sin(', 'math.sin(math.radians(')
        expresion = expresion.replace('cos(', 'math.cos(math.radians(')
        expresion = expresion.replace('tan(', 'math.tan(math.radians(')
        expresion = expresion.replace('sqrt(', 'math.sqrt(')
        return expresion

if __name__ == '__main__':
    root = tk.Tk()
    calculadora = CalculadoraCientifica(root)
    root.mainloop()
