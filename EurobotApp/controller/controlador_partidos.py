from model.matchDAO import DaoPartidos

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