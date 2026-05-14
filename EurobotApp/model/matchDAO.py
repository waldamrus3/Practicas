from model.conexionDB import ConexionBD
from model.match import Partido

class DaoPartidos:

    def __init__(self):
        self._conexion_bd = ConexionBD()

    def obtener_partidos(self):

        conexion = self._conexion_bd.conectar()
        if conexion is None:
            return []

        lista = []

        try:
            cursor = conexion.cursor()

            query = """
            SELECT ID_PARTIDO, FK_FASE, FK_ESTADO_PARTIDO,
                   FK_CAMPO,
                   nombreEquipo1, puntos1,
                   nombreEquipo2, puntos2
            FROM VistaPartido_Resultado2Equipos;
            """

            cursor.execute(query)
            filas = cursor.fetchall()

            for fila in filas:
                partido = Partido(
                    id=fila[0],
                    fase=fila[1],
                    estado=fila[2],
                    campo=fila[3],
                    equipo1=fila[4],
                    puntos1=fila[5],
                    equipo2=fila[6],
                    puntos2=fila[7]
                )
                lista.append(partido)

        except Exception as e:
            print("Error al obtener partidos:", e)

        finally:
            cursor.close()
            self._conexion_bd.cerrar()

        return lista
    
    def actualizar_campo(self, id_partido, nuevo_campo):

        conexion = self._conexion_bd.conectar()
        if conexion is None:
            return

        try:
            cursor = conexion.cursor()

            query = """
            UPDATE Partido
            SET FK_CAMPO = %s
            WHERE ID_PARTIDO = %s
            """

            cursor.execute(query, (nuevo_campo, id_partido))
            conexion.commit()  # SIN ESTO NO SE GUARDA

        except Exception as e:
            print("Error al actualizar campo:", e)

        finally:
            cursor.close()
            self._conexion_bd.cerrar()

    def actualizar_estado(self, id_partido, nuevo_estado):

        conexion = self._conexion_bd.conectar()
        if conexion is None:
            return

        try:
            cursor = conexion.cursor()

            query = """
            UPDATE Partido
            SET FK_ESTADO_PARTIDO = %s
            WHERE ID_PARTIDO = %s
            """

            cursor.execute(query, (nuevo_estado, id_partido))
            conexion.commit()

        except Exception as e:
            print("Error al actualizar estado:", e)

        finally:
            cursor.close()
            self._conexion_bd.cerrar()