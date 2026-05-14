from modelo.clasificacion import ClasificacionEquipo
from modelo.conexionBD import ConexionBD

class ClasificacionDAO:

    def __init__(self):
        self._conexion_bd = ConexionBD()

    def obtener_clasificacion(self, fase):

        conexion = self._conexion_bd.conectar()
        if conexion is None:
            return []

        lista = []

        try:
            cursor = conexion.cursor(dictionary=True)

            cursor.callproc("VISTA_ClasificacionFase", (fase,))

            for result in cursor.stored_results():
                filas = result.fetchall()

                for fila in filas:

                    equipo = ClasificacionEquipo(
                        posicion=fila["posicion"],
                        id_equipo=fila["ID_EQUIPO"],
                        nombre=fila["equipo"],
                        fase=fila["FK_FASE"],

                        programado=fila["programado"],
                        publicado=fila["publicado"],
                        en_juego=fila["en_juego"],
                        finalizado=fila["finalizado"],

                        puntos=fila["puntos"],

                        puntos_resto=fila["puntos_resto"]
                    )

                    lista.append(equipo)

        finally:
            cursor.close()
            self._conexion_bd.cerrar()

        return lista