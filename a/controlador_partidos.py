from modelo.matchDAO import DaoPartidos
from modelo.team import Equipo

class ControladorPartidos:

    def __init__(self, vista, dao):
        self._vista = vista
        self._dao = dao

    def cargar_partidos(self):

        # Obtiene la lista de partidos desde el DAO
        # y la pasa a la vista para mostrarla.

        lista_partidos = self._dao.obtener_partidos()
        self._vista.mostrar_partidos(lista_partidos)

    def refrescar_tabla(self):

        # Método opcional para actualizar la tabla

        self.cargar_partidos()

    def cambiar_campo(self, id_partido, nuevo_campo):
        self._dao.actualizar_campo(id_partido, nuevo_campo)

    def cambiar_estado(self, id_partido, nuevo_estado):
        self._dao.actualizar_estado(id_partido, nuevo_estado)
    
    def obtener_estados(self, id_partido):
        return self._dao.obtener_estados_partido(id_partido)
    
    def obtener_transiciones_estado(self, estado_actual):
        return self._dao.obtener_transiciones_estado(estado_actual)
    
    def crear_partidos(self):
        self._dao.crear_partidos()
        self.cargar_partidos()

    def crear_partido(self, fase, campo, equipo1, equipo2):

        self._dao.crear_partido(
            fase,
            campo,
            1,
            equipo1,
            2,
            equipo2
        )

