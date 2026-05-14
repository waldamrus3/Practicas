import tkinter as tk
from tkinter import ttk

class TableFrame(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        self.tree = ttk.Treeview(self)
        self.tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y")

        self.tree.configure(yscrollcommand=scrollbar.set)

    def cargar_datos(self, columnas, datos):

        self.tree.delete(*self.tree.get_children())
        self.tree["columns"] = columnas
        self.tree["show"] = "headings"

        for col in columnas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)

        for fila in datos:
            self.tree.insert("", "end", values=fila)
