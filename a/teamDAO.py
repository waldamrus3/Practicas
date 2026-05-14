from modelo.conexionBD import ConexionBD
from modelo.team import Equipo

class EquipoDAO:

    def __init__(self):
        self._conexion_bd = ConexionBD()

    def obtener_equipos(self, fase=None):

        conexion = self._conexion_bd.conectar()
        if conexion is None:
            return []

        lista_equipos = []

        try:
            cursor = conexion.cursor(dictionary=True)

            cursor.callproc("VISTA_ClasificacionFase", (fase,))

            for result in cursor.stored_results():
                filas = result.fetchall()

                for fila in filas:

                    equipo = Equipo(
                        posicion=fila["posicion"],
                        id=fila["ID_EQUIPO"],
                        nombre=fila["equipo"],
                        fase=fila["FK_FASE"],
                        programado=fila["programado"],
                        publicado=fila["publicado"],
                        enJuego=fila["en_juego"],
                        finalizado=fila["finalizado"],
                        puntos=fila["puntos"],
                        puntosResto=fila["puntos_resto"]
                    )

                    lista_equipos.append(equipo)

        except Exception as e:
            print("Error al obtener equipos:", e)

        finally:
            cursor.close()
            self._conexion_bd.cerrar()

        return lista_equipos