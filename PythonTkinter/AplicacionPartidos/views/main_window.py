import tkinter as tk
from tkinter import messagebox
from config import USE_DATABASE

if USE_DATABASE:
    from repository import Repository
else:
    from fake_repository import FakeRepository as Repository

from views.Table_frame import TableFrame

class MainWindow(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("Gestor de Partidos")
        self.geometry("900x500")

        self.repo = Repository()

        self.tabla = TableFrame(self)
        self.tabla.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        boton_frame = tk.Frame(self)
        boton_frame.pack(pady=5)

        tk.Button(
            boton_frame,
            text="Actualizar",
            command=self.cargar_datos
        ).pack()

        self.cargar_datos()

    def cargar_datos(self):
        try:
            columnas, datos = self.repo.listar_partidos()
            self.tabla.cargar_datos(columnas, datos)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar los datos:\n{e}")
