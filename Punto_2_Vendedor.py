
import tkinter as tk
from tkinter import messagebox


class IllegalArgumentException(Exception):
    pass


class Vendedor:

    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = None

    def imprimir(self):
        return (
            f"Nombre del vendedor: {self.nombre}\n"
            f"Apellidos del vendedor: {self.apellidos}\n"
            f"Edad del vendedor: {self.edad}"
        )

    def verificarEdad(self, edad):
        if edad < 18:
            raise IllegalArgumentException(
                "El vendedor debe ser mayor de 18 años."
            )

        if 0 <= edad < 120:
            self.edad = edad
        else:
            raise IllegalArgumentException(
                "La edad no puede ser negativa ni mayor o igual a 120."
            )


class VentanaPrincipal:

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Ejercicio 6.5 - Vendedor")
        self.ventana.geometry("480x430")
        self.ventana.resizable(False, False)

        self.crearInterfaz()

    def crearInterfaz(self):
        titulo = tk.Label(
            self.ventana,
            text="REGISTRO DE VENDEDORES",
            font=("Arial", 16, "bold")
        )
        titulo.pack(pady=15)

        frame = tk.Frame(self.ventana)
        frame.pack(pady=10)

        tk.Label(frame, text="Nombre:").grid(
            row=0, column=0, padx=8, pady=8, sticky="e"
        )
        self.nombre = tk.Entry(frame, width=25)
        self.nombre.grid(row=0, column=1, pady=8)

        tk.Label(frame, text="Apellidos:").grid(
            row=1, column=0, padx=8, pady=8, sticky="e"
        )
        self.apellidos = tk.Entry(frame, width=25)
        self.apellidos.grid(row=1, column=1, pady=8)

        tk.Label(frame, text="Edad:").grid(
            row=2, column=0, padx=8, pady=8, sticky="e"
        )
        self.edad = tk.Entry(frame, width=25)
        self.edad.grid(row=2, column=1, pady=8)

        boton = tk.Button(
            self.ventana,
            text="Validar vendedor",
            command=self.validar,
            width=20,
            bg="#2878B5",
            fg="white",
            font=("Arial", 10, "bold")
        )
        boton.pack(pady=10)

        tk.Label(
            self.ventana,
            text="Información del vendedor",
            font=("Arial", 11, "bold")
        ).pack(pady=5)

        self.salida = tk.Text(
            self.ventana,
            width=48,
            height=6,
            font=("Consolas", 10)
        )
        self.salida.pack(padx=10, pady=5)

        tk.Button(
            self.ventana,
            text="Limpiar",
            command=self.limpiar,
            width=15
        ).pack(pady=8)

    def validar(self):
        nombre = self.nombre.get().strip()
        apellidos = self.apellidos.get().strip()
        edadTexto = self.edad.get().strip()

        if not nombre or not apellidos or not edadTexto:
            messagebox.showwarning(
                "Campos vacíos",
                "Debe completar todos los campos."
            )
            return

        try:
            edad = int(edadTexto)
        except ValueError:
            messagebox.showerror(
                "Dato no válido",
                "La edad debe ser un número entero."
            )
            return

        vendedor = Vendedor(nombre, apellidos)

        try:
            vendedor.verificarEdad(edad)

            self.salida.delete("1.0", tk.END)
            self.salida.insert(tk.END, vendedor.imprimir())

            messagebox.showinfo(
                "Registro correcto",
                "El vendedor cumple con los requisitos de edad."
            )

        except IllegalArgumentException as error:
            self.salida.delete("1.0", tk.END)
            messagebox.showerror("Error de edad", str(error))

    def limpiar(self):
        self.nombre.delete(0, tk.END)
        self.apellidos.delete(0, tk.END)
        self.edad.delete(0, tk.END)
        self.salida.delete("1.0", tk.END)


class Principal:

    @staticmethod
    def main():
        ventana = tk.Tk()
        aplicacion = VentanaPrincipal(ventana)
        ventana.mainloop()


if __name__ == "__main__":
    Principal.main()
