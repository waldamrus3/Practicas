from modelo.teamDAO import EquipoDAO
from modelo.team import Equipo

class ControladorEquipos:

    def __init__(self, vista, dao):
        self._vista = vista
        self._dao = dao

    def cargar_equipos(self):
        
        # Obtiene la lista de equipos desde el DAO
        # y la pasa a la vista para mostrarla.

        lista_equipos = self._dao.obtener_equipos()
        self._vista.mostrar_equipos(lista_equipos)

    def refrescar_tabla(self):

        # Método opcional para actualizar la tabla en la vista.

        self.cargar_equipos()

    def obtener_equipos(self):
        return self._dao.obtener_equipos()
    

    def obtener_equipos_por_fase(self, fase):
        print("FASE QUE LLEGA:", fase)
        return self._dao.obtener_equipos(fase)