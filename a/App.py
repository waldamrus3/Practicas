import tkinter as tk
from vista.app_vista import AppVista
from controlador.controlador_equipos import ControladorEquipos
from controlador.controlador_partidos import ControladorPartidos
from modelo.teamDAO import EquipoDAO
from modelo.matchDAO import DaoPartidos

from modelo.clasificacionDAO import ClasificacionDAO
from controlador.controlador_clasificacion import ControladorClasificacion

def main():

    root = tk.Tk()
    vista = AppVista(root)

    # ----- EQUIPOS -----
    dao_equipos = EquipoDAO()
    controlador_equipos = ControladorEquipos(vista, dao_equipos)

    # ----- PARTIDOS -----
    dao_partidos = DaoPartidos()
    controlador_partidos = ControladorPartidos(vista, dao_partidos)

    # ----- CLASIFICACION -----
    dao_clasificacion = ClasificacionDAO()
    controlador_clasificacion = ControladorClasificacion(vista, dao_clasificacion)

    # Conectar vista con controlador de equipos
    vista.set_controlador(controlador_equipos)
    vista.set_controlador(controlador_partidos)
    vista.set_controlador(controlador_clasificacion)

    # Cargar datos iniciales
    controlador_equipos.cargar_equipos()
    controlador_partidos.cargar_partidos()
    controlador_clasificacion.cargar_clasificacion()

    root.mainloop()

if __name__ == "__main__":
    main()