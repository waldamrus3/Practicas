from model.teamDAO import EquipoDAO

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
