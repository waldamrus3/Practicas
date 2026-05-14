import tkinter as tk
from view.app_view import AppVista
from controller.controlador_equipos import ControladorEquipos
from controller.controlador_partidos import ControladorPartidos
from model.teamDAO import EquipoDAO
from model.matchDAO import DaoPartidos

def main():

    root = tk.Tk()
    vista = AppVista(root)

    # ----- EQUIPOS -----
    dao_equipos = EquipoDAO()
    controlador_equipos = ControladorEquipos(vista, dao_equipos)

    # ----- PARTIDOS -----
    dao_partidos = DaoPartidos()
    controlador_partidos = ControladorPartidos(vista, dao_partidos)

    # Conectar vista con controlador de equipos
    vista.set_controlador(controlador_equipos)
    vista.set_controlador(controlador_partidos)

    # Cargar datos iniciales
    controlador_equipos.cargar_equipos()
    controlador_partidos.cargar_partidos()

    root.mainloop()

if __name__ == "__main__":
    main()