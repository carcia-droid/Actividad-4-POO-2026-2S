
import tkinter as tk
from tkinter import scrolledtext


class PruebaExcepciones:

    def ejecutar(self):
        resultado = []

        # Primer bloque try
        resultado.append("Ingresando al primer try")

        try:
            cociente = 10000 / 0
            resultado.append("Después de la división")

        except ZeroDivisionError:
            resultado.append("División por cero")

        finally:
            resultado.append("Ingresando al primer finally")

        # Segundo bloque try
        resultado.append("Ingresando al segundo try")

        try:
            objeto = None
            objeto.toString()
            resultado.append("Imprimiendo objeto")

        except ZeroDivisionError:
            resultado.append("División por cero")

        except Exception:
            resultado.append("Ocurrió una excepción")

        finally:
            resultado.append("Ingresando al segundo finally")

        return "\n".join(resultado)


class VentanaPrincipal:

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Ejercicio 6.4 - Excepciones")
        self.ventana.geometry("550x430")
        self.ventana.resizable(False, False)

        self.prueba = PruebaExcepciones()

        titulo = tk.Label(
            ventana,
            text="MANEJO DE EXCEPCIONES",
            font=("Arial", 16, "bold")
        )
        titulo.pack(pady=15)

        descripcion = tk.Label(
            ventana,
            text="Ejecución de bloques try, except y finally",
            font=("Arial", 10)
        )
        descripcion.pack(pady=5)

        boton = tk.Button(
            ventana,
            text="Ejecutar programa",
            command=self.ejecutar,
            font=("Arial", 11, "bold"),
            bg="#2878B5",
            fg="white",
            width=20
        )
        boton.pack(pady=15)

        self.salida = scrolledtext.ScrolledText(
            ventana,
            width=60,
            height=14,
            font=("Consolas", 10)
        )
        self.salida.pack(padx=15, pady=10)

        limpiar = tk.Button(
            ventana,
            text="Limpiar",
            command=self.limpiar,
            width=15
        )
        limpiar.pack(pady=5)

    def ejecutar(self):
        self.salida.delete("1.0", tk.END)
        resultado = self.prueba.ejecutar()
        self.salida.insert(tk.END, resultado)

    def limpiar(self):
        self.salida.delete("1.0", tk.END)


class Principal:

    @staticmethod
    def main():
        ventana = tk.Tk()
        aplicacion = VentanaPrincipal(ventana)
        ventana.mainloop()


if __name__ == "__main__":
    Principal.main()
