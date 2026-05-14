from modelo.clasificacion import ClasificacionEquipo

class ControladorClasificacion:

    def __init__(self, vista, dao):
        self._vista = vista
        self._dao = dao

    def obtener_clasificacion(self, fase):
        return self._dao.obtener_clasificacion(fase)

    def cargar_clasificacion(self, fase=1):

        lista = self._dao.obtener_clasificacion(fase)

        self._vista.mostrar_equipos(lista)

    def refrescar_tabla(self):
        self.cargar_clasificacion()