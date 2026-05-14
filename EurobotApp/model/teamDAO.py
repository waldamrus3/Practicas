from model.conexionDB import ConexionBD
from model.team import Equipo


class EquipoDAO:

    def __init__(self, usar_procedure=False):
        self._conexion_bd = ConexionBD()
        self._usar_procedure = usar_procedure

    def obtener_equipos(self, fase_id=1):

        conexion = self._conexion_bd.conectar()
        if conexion is None:
            return []

        lista_equipos = []

        try:
            cursor = conexion.cursor()

            # 🔹 usamos el método privado
            filas = self._ejecutar_consulta(cursor, fase_id)

            for fila in filas:

                equipo = Equipo(
                    fila[0],
                    fila[1],
                    fila[2],
                    fila[3],
                    fila[4],
                    fila[5],
                    fila[6],
                    fila[7],
                    fila[8]    
                )

                lista_equipos.append(equipo)

        except Exception as e:
            print("Error al obtener equipos:", e)

        finally:
            cursor.close()
            self._conexion_bd.cerrar()

        return lista_equipos


    def _ejecutar_consulta(self, cursor, fase_id):

        if self._usar_procedure:
            cursor.callproc("obtener_clasificacion", (fase_id,))
            for result in cursor.stored_results():
                return result.fetchall()
        else:
            cursor.execute("""
                SELECT 
                    posicion,
                    ID_EQUIPO,
                    equipo,
                    FK_FASE,
                    programado,
                    publicado,
                    en_juego,
                    finalizado,
                    puntos_resto
                FROM VistaClasificacion_Fase
                WHERE FK_FASE = %s
                ORDER BY posicion ASC;
            """, (fase_id,))
            return cursor.fetchall()