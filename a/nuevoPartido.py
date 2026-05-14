import tkinter as tk
from tkinter import ttk, messagebox


class NuevoPartido(tk.Toplevel):

    CAMPOS = {
        "A": 1,
        "B": 2,
        "C": 3
    }

    def __init__(self, root, controlador_partidos, controlador_equipos):

        super().__init__(root)

        self.title("Nuevo Partido")
        self.geometry("350x320")
        self.resizable(False, False)

        self.controlador_partidos = controlador_partidos
        self.controlador_equipos = controlador_equipos

        self._crear_widgets()

    # ------------------------------------------------

    def _crear_widgets(self):

        frame = tk.Frame(self)
        frame.pack(padx=20, pady=20, fill="both", expand=True)

        # FASE
        tk.Label(frame, text="Fase").pack(anchor="w")

        self.combo_fase = ttk.Combobox(
            frame,
            values=[1, 3],
            state="readonly"
        )
        self.combo_fase.pack(fill="x", pady=5)

        self.combo_fase.bind("<<ComboboxSelected>>", self._filtrar_equipos)

        # CAMPO
        tk.Label(frame, text="Campo").pack(anchor="w")

        self.combo_campo = ttk.Combobox(
            frame,
            values=list(self.CAMPOS.keys()),
            state="readonly"
        )
        self.combo_campo.pack(fill="x", pady=5)

        # EQUIPO 1
        tk.Label(frame, text="Equipo 1").pack(anchor="w")

        self.combo_eq1 = ttk.Combobox(
            frame,
            state="readonly"
        )
        self.combo_eq1.pack(fill="x", pady=5)

        # EQUIPO 2
        tk.Label(frame, text="Equipo 2").pack(anchor="w")

        self.combo_eq2 = ttk.Combobox(
            frame,
            state="readonly"
        )
        self.combo_eq2.pack(fill="x", pady=5)

        # BOTON
        boton = tk.Button(
            frame,
            text="Crear Partido",
            bg="#38ADDB",
            fg="white",
            font=("Arial", 11, "bold"),
            command=self._crear_partido
        )

        boton.pack(pady=15)

    # ------------------------------------------------

    def _filtrar_equipos(self, event=None):

        fase = int(self.combo_fase.get())

        equipos = self.controlador_equipos.obtener_equipos_por_fase(fase)

        self.equipos_filtrados = equipos

        nombres = [e.nombre for e in equipos]

        self.combo_eq1.set("")
        self.combo_eq2.set("")

        self.combo_eq1["values"] = nombres
        self.combo_eq2["values"] = nombres

    # ------------------------------------------------

    def _crear_partido(self):

        fase = self.combo_fase.get()
        campo = self.combo_campo.get()
        eq1 = self.combo_eq1.get()
        eq2 = self.combo_eq2.get()

        if not fase or not campo or not eq1 or not eq2:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            self.destroy()
            return

        if eq1 == eq2:
            messagebox.showerror("Error", "Un equipo no puede jugar contra sí mismo")
            return

        fase = int(fase)
        campo_id = self.CAMPOS[campo]

        equipo1 = next(e for e in self.equipos_filtrados if e.nombre == eq1)
        equipo2 = next(e for e in self.equipos_filtrados if e.nombre == eq2)

        self.controlador_partidos.crear_partido(
            fase,
            campo_id,
            equipo1.id,
            equipo2.id
        )

        self.controlador_partidos.refrescar_tabla()

        self.destroy()