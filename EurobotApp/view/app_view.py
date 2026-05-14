import tkinter as tk
from tkinter import ttk
from clasesModificadas.tabla import Tabla


class AppVista(tk.Frame):

    CAMPOS_ID_A_NOMBRE = {1: "A", 2: "B", 3: "C"}
    CAMPOS_NOMBRE_A_ID = {v: k for k, v in CAMPOS_ID_A_NOMBRE.items()}

    ESTADOS_ID_A_NOMBRE = {
        1: "Programado",
        2: "Publicado",
        3: "En juego",
        4: "Finalizado",
        5: "Revisión",
        6: "Borrado",
        7: "Próximo"
    }
    ESTADOS_NOMBRE_A_ID = {v: k for k, v in ESTADOS_ID_A_NOMBRE.items()}

    def __init__(self, root):
        super().__init__(root)

        self.root = root
        self.root.title("Eurobot")
        self.root.geometry("1280x720")
        self.pack(fill="both", expand=True)

        self._controlador = None

        self._lista_original = []
        self.var_busqueda = tk.StringVar()

        self.crear_layout()

        # Variables del combobox de campo y estado
        self._combo_activo = None
        self._combo_fila = None
        self._combo_columna = None

    # ---------------------------------------------------
    def set_controlador(self, controlador):
        self._controlador = controlador

        self.boton_actualizar.config(
            command=self._controlador.refrescar_tabla
        )

    # ---------------------------------------------------
    def crear_barra_superior(self):

        frame_superior = tk.Frame(self)
        frame_superior.grid(row=0, column=0, columnspan=2,
                            sticky="ew", padx=10, pady=10)

        # Botón actualizar
        self.boton_actualizar = tk.Button(
            frame_superior,
            text="Actualizar",
            bg="#38ADDB",
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            padx=10,
            pady=5
        )
        self.boton_actualizar.pack(side="left")

        # Label buscar
        tk.Label(
            frame_superior,
            text="Buscar:",
            font=("Arial", 11, "bold")
        ).pack(side="right", padx=5)

        # Entry buscar
        self.entry_busqueda = tk.Entry(
            frame_superior,
            textvariable=self.var_busqueda,
            font=("Arial", 11),
            width=25
        )
        self.entry_busqueda.pack(side="right")

        self.var_busqueda.trace_add("write", self._filtrar)

    # ---------------------------------------------------
    def crear_layout(self):

        # Fila 0 → barra superior
        # Fila 1 → tablas
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)

        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=7)

        self.crear_barra_superior()
        self.crear_tabla_clasificacion()
        self.crear_tabla_partidos()

    # ===================================================
    # TABLA CLASIFICACIÓN (USANDO Tabla)
    # ===================================================
    def crear_tabla_clasificacion(self):

        frame = ttk.LabelFrame(self, text="Clasificación")
        frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        self.tabla_clasificacion = Tabla(
            frame,
            cabecera=["Posición", "ID", "Equipo", "Fase", "R", "P", "J", "F", "Puntos Resto"],
            ancho=(70, 50, 60, 50, 10, 10, 10, 10, 200),
            ajuste=(0, 1, 0, 0, 1, 1, 1, 1, 0),
            alineacion=("C", "L", "C", "C", "C", "C", "C", "C", "C"),
            alto_cabecera=30,
            alto_datos=25,
            color_cabecera="#38ADDB",
            color_filas="white",
            fuente_cabecera=("Arial", 11, "bold"),
            fuente_filas=("Arial", 10, "")
        )

    def mostrar_equipos(self, lista_equipos):

        self._lista_original = lista_equipos
        self._refrescar_tabla(lista_equipos)

    def _refrescar_tabla(self, lista):

        datos = []

        for equipo in lista:
            datos.append([
                equipo.posicion,
                equipo.id,
                equipo.nombre,
                equipo.fase,
                equipo.programado,
                equipo.publicado,
                equipo.enJuego,
                equipo.finalizado,
                equipo.puntosResto
            ])

        formateados = Tabla.formatear_lista_tabla(
            [[i + 1] + fila for i, fila in enumerate(datos)]
        )

        self.tabla_clasificacion.refrescar(formateados)

    def _filtrar(self, *args):

        texto = self.var_busqueda.get().lower()

        if not texto:
            filtrados = self._lista_original
        else:
            filtrados = [
                e for e in self._lista_original
                if texto in e.nombre.lower()
            ]

        self._refrescar_tabla(filtrados)

    def cambio_campo(self, fila, evento):

        self._activar_combobox(
            fila,
            2,
            self.CAMPOS_ID_A_NOMBRE,
            "campo"
        )
        return "break"

    def cambio_estado_partido(self, fila, evento):

        self._activar_combobox(
            fila,
            6,
            self.ESTADOS_ID_A_NOMBRE,
            "estado"
        )     
        return "break"  

    # ===================================================
    # TABLA PARTIDOS (USANDO Tabla)
    # ===================================================
    def crear_tabla_partidos(self):

        frame = ttk.LabelFrame(self, text="Partidos")
        frame.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)

        self.tabla_partidos = Tabla(
            frame,
            cabecera=["ID P", "Campo", "Fase", "Equipo 1", "P1", "Equipo 2", "P2", "Estado"],
            ancho=(60, 60, 50, 80, 30, 80, 30, 80),
            ajuste=(0, 0, 0, 1, 1, 0, 0, 0),
            alineacion=("C", "C", "C","C", "L", "C", "C", "C"),
            alto_cabecera=30,
            alto_datos=25,
            color_cabecera="#38ADDB",
            color_filas="white",
            fuente_cabecera=("Arial", 11, "bold"),
            fuente_filas=("Arial", 10, "")
        )

        self.tabla_partidos.añadir_evento("<Button-1>", 2, self.cambio_campo)

        self.tabla_partidos.añadir_evento("<Button-1>", 7, self.cambio_estado_partido)

        # Callback cuando se modifica una celda
        # self.tabla_partidos.callback_celda = self._celda_modificada

        # # Combobox para Estado
        # self.tabla_partidos.definir_widget_columna(
        #     6,
        #     ttk.Combobox,
        #     values=list(self.ESTADOS_NOMBRE_A_ID.keys()),
        #     state="readonly",
        #     width=12
        # )

        # # Combobox para Campo
        # self.tabla_partidos.definir_widget_columna(
        #     2,
        #     ttk.Combobox,
        #     values=list(self.CAMPOS_NOMBRE_A_ID.keys()),
        #     state="readonly",
        #     width=12
        # )

    def mostrar_partidos(self, lista_partidos):

        self._lista_partidos = lista_partidos

        datos = []

        for partido in lista_partidos:
            datos.append([
                partido.id,
                self.CAMPOS_ID_A_NOMBRE.get(partido.campo, "?"),
                partido.fase,
                partido.equipo1,
                partido.puntos1,
                partido.equipo2,
                partido.puntos2,
                self.ESTADOS_ID_A_NOMBRE.get(partido.estado, "?")
            ])

        formateados = Tabla.formatear_lista_tabla(
            [[i] + fila for i, fila in enumerate(datos)]
        )

        self.tabla_partidos.refrescar(formateados)

    # ===================================================
    # CALLBACK MODIFICACIÓN CELDA
    # ===================================================
    def _celda_modificada(self, fila, columna, valor):

        print("CELDA MODIFICADA:", fila, columna, valor)

        partido = self._lista_partidos[fila]
        id_partido = partido.id

        print("ID_PARTIDO real:", id_partido)

        if columna == 2:  # Campo
            nuevo_id = self.CAMPOS_NOMBRE_A_ID.get(valor)
            if nuevo_id:
                self._controlador.cambiar_campo(id_partido, nuevo_id)

        elif columna == 7:  # Estado
            nuevo_id = self.ESTADOS_NOMBRE_A_ID.get(valor)
            if nuevo_id:
                self._controlador.cambiar_estado(id_partido, nuevo_id)

    ''' Este método es el encargado de activar el combobox al detectar el click
        sobre el campo de la tabla '''
    
    def _activar_combobox(self, fila, columna, diccionario_id_a_nombre, atributo_modelo):

        self._desactivar_combobox()

        partido = self._lista_partidos[fila]

        frame = self.tabla_partidos.controles[fila]['F'][columna]
        label = self.tabla_partidos.controles[fila]['L'][columna]

        # Obtener ID real del modelo
        id_actual = getattr(partido, atributo_modelo)

        # Convertir a nombre visible
        valor_actual = diccionario_id_a_nombre.get(id_actual, "")

        label.pack_forget()

        combo = ttk.Combobox(
            frame,
            values=list(diccionario_id_a_nombre.values()),
            state="readonly"
        )

        combo.set(valor_actual)
        combo.pack(fill="both", expand=True)
        combo.focus()

        self._combo_activo = combo
        self._combo_fila = fila
        self._combo_columna = columna
        self._combo_diccionario = diccionario_id_a_nombre
        self._combo_atributo = atributo_modelo

        combo.bind("<<ComboboxSelected>>", self._valor_seleccionado)
        combo.bind("<Escape>", lambda e: self._desactivar_combobox())

        self.root.bind("<Button-1>", self._click_fuera, add="+")

    def _desactivar_combobox(self):

        if not self._combo_activo:
            return

        fila = self._combo_fila
        columna = self._combo_columna

        combo = self._combo_activo
        label = self.tabla_partidos.controles[fila]['L'][columna]

        combo.destroy()
        label.pack(fill="both", expand=True)

        self._combo_activo = None
        self._combo_fila = None
        self._combo_columna = None
        self._combo_diccionario = None
        self._combo_atributo = None

        self.root.unbind("<Button-1>")

    def _click_fuera(self, event):

        if not self._combo_activo:
            return

        widget = event.widget

        if widget != self._combo_activo:
            self._desactivar_combobox()

    def _valor_seleccionado(self, event):

        combo = self._combo_activo
        valor_nombre = combo.get()

        fila = self._combo_fila
        columna = self._combo_columna

        partido = self._lista_partidos[fila]
        id_partido = partido.id

        # Convertimos nombre → ID
        nombre_a_id = {v: k for k, v in self._combo_diccionario.items()}
        nuevo_id = nombre_a_id.get(valor_nombre)

        if nuevo_id is None:
            self._desactivar_combobox()
            return

        # Actualizar modelo en memoria
        setattr(partido, self._combo_atributo, nuevo_id)

        # Llamar controlador
        if columna == 2:
            self._controlador.cambiar_campo(id_partido, nuevo_id)

        elif columna == 6:
            self._controlador.cambiar_estado(id_partido, nuevo_id)

        # Actualizar texto del label
        label = self.tabla_partidos.controles[fila]['L'][columna]
        label.config(text=valor_nombre)

        self._desactivar_combobox()