import tkinter as tk
from tkinter import messagebox

class ValidacionException(Exception):
    pass

class Programador:
    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos

class EquipoMaratonProgramacion:
    def __init__(self, nombreEquipo, universidad, lenguajeProgramacion):
        self.nombreEquipo = nombreEquipo
        self.universidad = universidad
        self.lenguajeProgramacion = lenguajeProgramacion
        self.tamanoEquipo = 0
        self.programadores = []

    def estaLleno(self):
        return self.tamanoEquipo == 3

    def anadirProgramador(self, programador):
        if self.estaLleno():
            raise ValidacionException("El equipo está completo. No se puede agregar otro programador.")
        self.programadores.append(programador)
        self.tamanoEquipo += 1

    @staticmethod
    def validarCampo(campo):
        if not campo or len(campo) > 20:
            raise ValidacionException("El campo debe tener entre 1 y 20 caracteres.")
        if any(caracter.isdigit() for caracter in campo):
            raise ValidacionException("El nombre o apellido no puede tener dígitos.")

class VentanaPrincipal:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Ejercicio 6.7 - Equipo de maratón")
        self.ventana.geometry("650x650")
        self.ventana.resizable(False, False)
        self.crearInterfaz()

    def crearInterfaz(self):
        tk.Label(self.ventana, text="REGISTRO DE EQUIPO DE MARATÓN",
                 font=("Arial", 15, "bold")).pack(pady=10)
        datos = tk.LabelFrame(self.ventana, text="Datos del equipo", padx=10, pady=8)
        datos.pack(fill="x", padx=15, pady=5)

        self.nombreEquipo = self.campo(datos, "Nombre del equipo:", 0)
        self.universidad = self.campo(datos, "Universidad:", 1)
        self.lenguaje = self.campo(datos, "Lenguaje de programación:", 2)

        integrantes = tk.LabelFrame(self.ventana, text="Programadores (mínimo 2, máximo 3)",
                                    padx=10, pady=8)
        integrantes.pack(fill="x", padx=15, pady=8)
        self.programadores = []
        for i in range(3):
            tk.Label(integrantes, text=f"Integrante {i+1}").grid(
                row=i*2, column=0, columnspan=2, sticky="w", pady=(5, 0))
            nombre = self.campo(integrantes, "Nombre:", i*2+1, columna=0)
            apellido = self.campo(integrantes, "Apellidos:", i*2+1, columna=2)
            self.programadores.append((nombre, apellido))

        tk.Button(self.ventana, text="Registrar equipo", command=self.registrar,
                  bg="#2878B5", fg="white", font=("Arial", 10, "bold"),
                  width=20).pack(pady=10)
        self.salida = tk.Text(self.ventana, width=75, height=10,
                              font=("Consolas", 9))
        self.salida.pack(padx=12, pady=5)
        tk.Button(self.ventana, text="Limpiar", command=self.limpiar,
                  width=15).pack(pady=5)

    def campo(self, contenedor, etiqueta, fila, columna=0):
        tk.Label(contenedor, text=etiqueta).grid(
            row=fila, column=columna, padx=5, pady=4, sticky="e")
        entrada = tk.Entry(contenedor, width=23)
        entrada.grid(row=fila, column=columna+1, padx=5, pady=4)
        return entrada

    def registrar(self):
        nombre = self.nombreEquipo.get().strip()
        universidad = self.universidad.get().strip()
        lenguaje = self.lenguaje.get().strip()
        if not nombre or not universidad or not lenguaje:
            messagebox.showwarning("Campos vacíos", "Complete los datos del equipo.")
            return

        equipo = EquipoMaratonProgramacion(nombre, universidad, lenguaje)
        try:
            cantidad = 0
            for entradaNombre, entradaApellido in self.programadores:
                n = entradaNombre.get().strip()
                a = entradaApellido.get().strip()
                if not n and not a:
                    continue
                if not n or not a:
                    raise ValidacionException("Complete nombre y apellidos del integrante.")
                EquipoMaratonProgramacion.validarCampo(n)
                EquipoMaratonProgramacion.validarCampo(a)
                equipo.anadirProgramador(Programador(n, a))
                cantidad += 1

            if cantidad < 2:
                raise ValidacionException("El equipo debe tener mínimo dos programadores.")

            self.salida.delete("1.0", tk.END)
            self.salida.insert(tk.END, f"Equipo: {equipo.nombreEquipo}\n")
            self.salida.insert(tk.END, f"Universidad: {equipo.universidad}\n")
            self.salida.insert(tk.END, f"Lenguaje: {equipo.lenguajeProgramacion}\n")
            self.salida.insert(tk.END, f"Integrantes ({equipo.tamanoEquipo}):\n")
            for p in equipo.programadores:
                self.salida.insert(tk.END, f"- {p.nombre} {p.apellidos}\n")
            messagebox.showinfo("Registro correcto", "El equipo fue registrado correctamente.")
        except ValidacionException as error:
            messagebox.showerror("Error de validación", str(error))

    def limpiar(self):
        for entrada in (self.nombreEquipo, self.universidad, self.lenguaje):
            entrada.delete(0, tk.END)
        for par in self.programadores:
            par[0].delete(0, tk.END)
            par[1].delete(0, tk.END)
        self.salida.delete("1.0", tk.END)

class Principal:
    @staticmethod
    def main():
        ventana = tk.Tk()
        VentanaPrincipal(ventana)
        ventana.mainloop()

if __name__ == "__main__":
    Principal.main()
