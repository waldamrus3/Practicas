import tkinter as tk
from tkinter import ttk
from vista.tabla import Tabla
from vista.toolTip import ToolTip
from vista.nuevoPartido import NuevoPartido

# tooltip en puntuacion en tabla equipos para desplegar puntuacion_resto (en caso de empate
# podrá verse la puntuacion completa para ver el por que de la diferencia)

class AppVista(tk.Frame):

    CAMPOS_ID_A_NOMBRE = {1: "A", 2: "B", 3: "C"}
    CAMPOS_NOMBRE_A_ID = {v: k for k, v in CAMPOS_ID_A_NOMBRE.items()}

    def __init__(self, root):
        super().__init__(root)

        self.root = root
        self.root.title("Eurobot")
        self.root.geometry("1280x720")
        self.pack(fill="both", expand=True)

        self._controlador_partidos = None
        self._controlador_equipos = None
        self._controlador_clasificacion = None

        self._lista_original = []
        self.var_busqueda = tk.StringVar()

        self.crear_layout()

        # Variables del combobox de campo y estado
        self._combo_activo = None
        self._combo_fila = None
        self._combo_columna = None

    # ---------------------------------------------------

    def set_controlador(self, controlador):
        # Detectar tipo automáticamente
        from controlador.controlador_equipos import ControladorEquipos
        from controlador.controlador_partidos import ControladorPartidos
        from controlador.controlador_clasificacion import ControladorClasificacion

        if isinstance(controlador, ControladorEquipos):
            self._controlador_equipos = controlador

        elif isinstance(controlador, ControladorPartidos):
            self._controlador_partidos = controlador
        
        elif isinstance(controlador, ControladorClasificacion):
            self._controlador_clasificacion = controlador

        # Configurar botón solo cuando ambos existan
        if hasattr(self, "_controlador_equipos") and hasattr(self, "_controlador_partidos"):
            self.boton_actualizar.config(
                command=self._refrescar_todo
            )

    def _refrescar_todo(self):
        self._controlador_equipos.refrescar_tabla()
        self._controlador_partidos.refrescar_tabla()
        self._controlador_clasificacion.refrescar_tabla()

    # ---------------------------------------------------

    def _abrir_formulario_partido(self):

        NuevoPartido(
            self.root,
            self._controlador_partidos,
            self._controlador_equipos
        )
    
    def _pintar_fila_partido(self, fila, estado_texto):

        colores = {
            "PROGRAMADO": "#DAF82E",
            "PUBLICADO":  "#7AF3FC",
            "EN JUEGO":   "#76FA76",
            "FINALIZADO": "#EB5757",
            "REVISION":   "#916197",
            "BORRADO":    "#6D0A0A",
            "PROXIMO":    "#6DDD39"
        }

        color = colores.get(estado_texto, "white")

        # Accedemos a los labels de esa fila
        controles = self.tabla_partidos._Tabla__controles

        for col, label in controles[fila]['L'].items():
            label.config(bg=color)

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

        # Fila 0 -> barra superior
        # Fila 1 -> tablas
        # Fila 2 -> botones

        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=0)

        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=7)

        self.crear_barra_superior()
        self.crear_tabla_clasificacion()
        self.crear_tabla_partidos()
        self.crear_boton_partido()

    def crear_boton_partido(self):

        frame_boton = tk.Frame(self)
        frame_boton.grid(row=2, column=1, sticky="e", padx=20, pady=10)

        boton = tk.Button(
            frame_boton,
            text="Añadir partido",
            bg="#38ADDB",
            fg="white",
            font=("Arial", 11, "bold"),
            command=self._abrir_formulario_partido
        )

        boton.pack()

    def _nueva_fila_partido(self):

        from modelo.match import Partido

        partido_temp = Partido(
            id=None,
            campo=None,
            fase=None,
            estado=None,
            equipo1=None,
            equipo2=None,
        )

        self._lista_partidos.append(partido_temp)

        nueva_fila = [
            "",
            "",
            "",
            "",
            "",
            ""
        ]

        datos = Tabla.formatear_lista_tabla([
            [len(self._lista_partidos)-1] + nueva_fila
        ])

        self.tabla_partidos.refrescar(datos, solo_actualizar=True)

        # obtener última fila REAL de la tabla
        fila = len(self.tabla_partidos._Tabla__controles) - 1

        # activar combobox
        self._activar_combobox_equipo(fila, 3)

    def _activar_combobox_equipo(self, fila, columna):

        equipos = self._controlador_equipos.obtener_equipos()

        dic = {e.id: e.nombre for e in equipos}

        atributo = "equipo1" if columna == 3 else "equipo2"

        self._activar_combobox(
            fila,
            columna,
            dic,
            atributo
        )

    # TABLA CLASIFICACIÓN (USANDO Tabla)
    
    def crear_tabla_clasificacion(self):

        frame = ttk.LabelFrame(self, text="Clasificación")
        frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        self.tabla_clasificacion = Tabla(
            frame,
            cabecera=["Posición", "ID", "Equipo", "Fase", "R", "P", "J", "F", "Puntuación"],
            ancho=(70, 50, 60, 50, 10, 10, 10, 10, 100),
            ajuste=(0, 1, 0, 0, 1, 1, 1, 1, 0),
            alineacion=("C", "L", "C", "C", "C", "C", "C", "C", "C"),
            alto_cabecera=30,
            alto_datos=25,
            color_cabecera="#38ADDB",
            color_filas="white",
            fuente_cabecera=("Arial", 11, "bold"),
            fuente_filas=("Arial", 10, "")
        )

    def _pintar_clasificacion(self, lista):

        colores = {
            1: "#FFD700",  # oro
            2: "#C0C0C0",  # plata
            3: "#CD7F32"   # bronce
        }

        controles = self.tabla_clasificacion._Tabla__controles

        for fila, equipo in zip(controles.keys(), lista):

            color = colores.get(equipo.posicion, "white")

            for col, label in controles[fila]['L'].items():
                label.config(bg=color)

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
                equipo.en_juego,
                equipo.finalizado,
                equipo.puntos,
                
            ])

        formateados = Tabla.formatear_lista_tabla(
            [[i + 1] + fila for i, fila in enumerate(datos)]
        )

        self.tabla_clasificacion.refrescar(formateados)

        controles = self.tabla_clasificacion._Tabla__controles

        for fila, equipo in zip(controles.keys(), lista):

            label = controles[fila]['L'][8]

            ToolTip(label, f"Puntos Resto: {equipo.puntos_resto}")

        self._pintar_clasificacion(lista)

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
            1,
            self.CAMPOS_ID_A_NOMBRE,
            "campo"
        )
        return "break"

    def cambio_estado_partido(self, fila, evento):

        partido = self._lista_partidos[fila]

        estados_bd = self._controlador_partidos.obtener_transiciones_estado(
            partido.estado
        )

        diccionario_estados = {
            int(e["id"]): e["descripcion"]
            for e in estados_bd
        }

        # Asegurar estado actual presente
        if partido.estado not in diccionario_estados:
            diccionario_estados[partido.estado] = partido.descripcion_estado

        self._activar_combobox(
            fila,
            5,
            diccionario_estados,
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
            cabecera=["ID P", "Campo", "Fase", "Equipo 1", "Equipo 2", "Estado"],
            ancho=(60, 60, 50, 80, 80, 100),
            ajuste=(0, 0, 0, 1, 1, 0),
            alineacion=("C", "C", "C", "L", "C", "C"),
            alto_cabecera=30,
            alto_datos=25,
            color_cabecera="#38ADDB",
            color_filas="white",
            fuente_cabecera=("Arial", 11, "bold"),
            fuente_filas=("Arial", 10, "")
        )

        self.tabla_partidos.añadir_evento("<Button-1>", 1, self.cambio_campo)
        self.tabla_partidos.añadir_evento("<Button-1>", 5, self.cambio_estado_partido)

        self.tabla_partidos.añadir_evento("<Button-1>", 3, self._evento_equipo1)
        self.tabla_partidos.añadir_evento("<Button-1>", 4, self._evento_equipo2)


    def _evento_equipo1(self, fila, evento):

        self._activar_combobox_equipo(fila, 3)
        return "break"

    def _evento_equipo2(self, fila, evento):

        self._activar_combobox_equipo(fila, 4)
        return "break"

    def mostrar_partidos(self, lista_partidos):

        self._lista_partidos = lista_partidos
        datos = []

        for partido in lista_partidos:

            # Obtener todos los estados posibles del partido
            estados = self._controlador_partidos.obtener_estados(partido.id)

            descripcion_estado = None

            for e in estados:
                if int(e["id"]) == int(partido.estado):
                    descripcion_estado = e["descripcion"]
                    break

            # Si no lo encontró, forzamos búsqueda adicional
            if descripcion_estado is None:

                # Intentar buscar usando transiciones
                estados_extra = self._controlador_partidos.obtener_transiciones_estado(
                    partido.estado
                )

                for e in estados_extra:
                    if int(e["id"]) == int(partido.estado):
                        descripcion_estado = e["descripcion"]
                        break

            # Si aún no existe, mostramos algo claro
            if descripcion_estado is None:
                descripcion_estado = f"Estado {partido.estado}"

            partido.descripcion_estado = descripcion_estado

            datos.append([
                partido.id,
                self.CAMPOS_ID_A_NOMBRE.get(partido.campo, "?"),
                partido.fase,
                partido.equipo1,
                partido.equipo2,
                descripcion_estado
            ])

        formateados = Tabla.formatear_lista_tabla(
            [[i] + fila for i, fila in enumerate(datos)]
        )

        self.tabla_partidos.refrescar(formateados)

        for i, partido in enumerate(self._lista_partidos):
            estado = partido.descripcion_estado
            self._pintar_fila_partido(i, estado)

    ''' Este método es el encargado de activar el combobox al detectar el click
        sobre el campo de la tabla '''
    
    def _activar_combobox(self, fila, columna, diccionario_id_a_nombre, atributo_modelo):

        self._desactivar_combobox()

        partido = self._lista_partidos[fila]

        frame = self.tabla_partidos._Tabla__controles[fila]['F'][columna]
        label = self.tabla_partidos._Tabla__controles[fila]['L'][columna]

        # Obtener ID real del modelo
        valor = getattr(partido, atributo_modelo, None)

        id_actual = valor if valor else None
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
        label = self.tabla_partidos._Tabla__controles[fila]['L'][columna]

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

        valor_nombre = self._combo_activo.get()

        fila = self._combo_fila
        columna = self._combo_columna

        partido = self._lista_partidos[fila]
        id_partido = partido.id

        # Convertir nombre → id
        nombre_a_id = {v: k for k, v in self._combo_diccionario.items()}
        nuevo_id = nombre_a_id.get(valor_nombre)

        if nuevo_id is None:
            self._desactivar_combobox()
            return

        # Actualizar modelo en memoria
        setattr(partido, self._combo_atributo, nuevo_id)

        # Si el partido aún no existe en BD y ya tiene todos los datos
        if partido.id is None:

            if partido.equipo1 and partido.equipo2 and partido.campo:

                nuevo_id = self._controlador_partidos.crear_partido(
                    partido.equipo1,
                    partido.equipo2,
                    partido.campo
                )

                partido.id = nuevo_id
                id_partido = nuevo_id

        # Actualizar BD
        # Actualizar BD
        if columna == 1:
            self._controlador_partidos.cambiar_campo(id_partido, nuevo_id)

        elif columna == 5:
            self._controlador_partidos.cambiar_estado(id_partido, nuevo_id)

            # Guardar nueva descripción
            partido.descripcion_estado = valor_nombre

        # Actualizar label directamente
        label = self.tabla_partidos._Tabla__controles[fila]['L'][columna]
        label.config(text=valor_nombre)

        # Refrescar SOLO esa fila para recolorear
        self.tabla_partidos.refrescar(
            Tabla.formatear_lista_tabla([[
                fila,
                partido.id,
                self.CAMPOS_ID_A_NOMBRE.get(partido.campo, "?"),
                partido.fase,
                partido.equipo1,
                partido.equipo2,
                partido.descripcion_estado
            ]]),
            solo_actualizar=True
        )

        self._pintar_fila_partido(fila, partido.descripcion_estado)

        self._desactivar_combobox()

    def _guardar_partido(self, ventana, nombre_eq1, nombre_eq2, campo_nombre, equipos):

        if not nombre_eq1 or not nombre_eq2 or not campo_nombre:
            return

        if nombre_eq1 == nombre_eq2:
            tk.messagebox.showerror("Error", "Un equipo no puede jugar contra sí mismo")
            return

        # convertir nombre -> id
        equipo1_id = next(e.id for e in equipos if e.nombre == nombre_eq1)
        equipo2_id = next(e.id for e in equipos if e.nombre == nombre_eq2)

        campo_id = self.CAMPOS_NOMBRE_A_ID[campo_nombre]

        # crear partido
        self._controlador_partidos.crear_partido(
            equipo1_id,
            equipo2_id,
            campo_id
        )

        ventana.destroy()

        # refrescar tabla
        self._controlador_partidos.refrescar_tabla()