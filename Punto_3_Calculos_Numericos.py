import tkinter as tk
from tkinter import messagebox
import math

class ArithmeticException(Exception):
    pass

class InputMismatchException(Exception):
    pass

class CalculosNumericos:
    @staticmethod
    def calcularLogaritmoNeperiano(valor):
        if valor <= 0:
            raise ArithmeticException("El valor debe ser un número positivo.")
        return math.log(valor)

    @staticmethod
    def calcularRaizCuadrada(valor):
        if valor <= 0:
            raise ArithmeticException("El valor debe ser un número positivo.")
        return math.sqrt(valor)

class VentanaPrincipal:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Ejercicio 6.6 - Cálculos numéricos")
        self.ventana.geometry("520x390")
        self.ventana.resizable(False, False)
        self.crearInterfaz()

    def crearInterfaz(self):
        tk.Label(self.ventana, text="CÁLCULOS NUMÉRICOS",
                 font=("Arial", 16, "bold")).pack(pady=15)
        tk.Label(self.ventana, text="Ingrese un valor numérico:").pack(pady=5)
        self.entrada = tk.Entry(self.ventana, width=25, font=("Arial", 11))
        self.entrada.pack(pady=5)

        tk.Button(self.ventana, text="Calcular", command=self.calcular,
                  width=18, bg="#2878B5", fg="white").pack(pady=12)
        tk.Label(self.ventana, text="Resultados",
                 font=("Arial", 11, "bold")).pack()
        self.salida = tk.Text(self.ventana, width=58, height=9,
                              font=("Consolas", 10))
        self.salida.pack(padx=12, pady=8)
        tk.Button(self.ventana, text="Limpiar", command=self.limpiar,
                  width=15).pack(pady=5)

    def calcular(self):
        texto = self.entrada.get().strip()
        self.salida.delete("1.0", tk.END)
        try:
            valor = float(texto)
        except ValueError:
            try:
                raise InputMismatchException("El valor debe ser numérico.")
            except InputMismatchException as error:
                messagebox.showerror("Dato no válido", str(error))
                return

        try:
            resultado = CalculosNumericos.calcularLogaritmoNeperiano(valor)
            self.salida.insert(tk.END,
                f"Logaritmo neperiano: {resultado:.4f}\n")
        except ArithmeticException as error:
            self.salida.insert(tk.END, f"Logaritmo: {error}\n")

        try:
            resultado = CalculosNumericos.calcularRaizCuadrada(valor)
            self.salida.insert(tk.END,
                f"Raíz cuadrada: {resultado:.4f}\n")
        except ArithmeticException as error:
            self.salida.insert(tk.END, f"Raíz cuadrada: {error}\n")

    def limpiar(self):
        self.entrada.delete(0, tk.END)
        self.salida.delete("1.0", tk.END)

class Principal:
    @staticmethod
    def main():
        ventana = tk.Tk()
        VentanaPrincipal(ventana)
        ventana.mainloop()

if __name__ == "__main__":
    Principal.main()
