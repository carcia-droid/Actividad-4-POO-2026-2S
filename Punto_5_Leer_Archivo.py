import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

class LeerArchivo:
    def leerContenido(self, rutaArchivo):
        try:
            with open(rutaArchivo, "r", encoding="utf-8") as archivo:
                contenido = archivo.read()
            return contenido
        except FileNotFoundError:
            raise FileNotFoundError("No se encontró el archivo seleccionado.")
        except OSError as error:
            raise OSError(f"No se pudo leer el archivo: {error}")

class VentanaPrincipal:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Ejercicio 6.8 - Leer archivo")
        self.ventana.geometry("700x520")
        self.ventana.resizable(False, False)
        self.lector = LeerArchivo()
        self.crearInterfaz()

    def crearInterfaz(self):
        tk.Label(self.ventana, text="LECTURA DE ARCHIVOS DE TEXTO",
                 font=("Arial", 16, "bold")).pack(pady=15)
        tk.Label(self.ventana, text="Seleccione un archivo de texto (.txt):",
                 font=("Arial", 10)).pack(pady=5)

        marco = tk.Frame(self.ventana)
        marco.pack(pady=5)
        self.ruta = tk.Entry(marco, width=62)
        self.ruta.grid(row=0, column=0, padx=5)
        tk.Button(marco, text="Buscar archivo",
                  command=self.seleccionarArchivo).grid(row=0, column=1, padx=5)

        tk.Button(self.ventana, text="Leer archivo", command=self.leerArchivo,
                  width=20, bg="#2878B5", fg="white",
                  font=("Arial", 10, "bold")).pack(pady=12)
        tk.Label(self.ventana, text="Contenido del archivo:",
                 font=("Arial", 11, "bold")).pack(pady=5)
        self.salida = scrolledtext.ScrolledText(
            self.ventana, width=82, height=19, font=("Consolas", 10))
        self.salida.pack(padx=12, pady=5)
        tk.Button(self.ventana, text="Limpiar", command=self.limpiar,
                  width=15).pack(pady=8)

    def seleccionarArchivo(self):
        ruta = filedialog.askopenfilename(
            title="Seleccionar archivo de texto",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")])
        if ruta:
            self.ruta.delete(0, tk.END)
            self.ruta.insert(0, ruta)

    def leerArchivo(self):
        ruta = self.ruta.get().strip()
        if not ruta:
            messagebox.showwarning("Archivo no seleccionado",
                                   "Seleccione un archivo de texto antes de continuar.")
            return
        try:
            contenido = self.lector.leerContenido(ruta)
            self.salida.delete("1.0", tk.END)
            self.salida.insert(tk.END, contenido)
            messagebox.showinfo("Lectura correcta",
                                "El contenido del archivo se mostró correctamente.")
        except (FileNotFoundError, OSError) as error:
            self.salida.delete("1.0", tk.END)
            messagebox.showerror("Error de lectura", str(error))

    def limpiar(self):
        self.ruta.delete(0, tk.END)
        self.salida.delete("1.0", tk.END)

class Principal:
    @staticmethod
    def main():
        ventana = tk.Tk()
        VentanaPrincipal(ventana)
        ventana.mainloop()

if __name__ == "__main__":
    Principal.main()
