from modelo.conexionBD import ConexionBD
from modelo.match import Partido
import json

class DaoPartidos:

    def __init__(self):
        self._conexion_bd = ConexionBD()

    def obtener_partidos(self, fase=None, estado=None):

        conexion = self._conexion_bd.conectar()
        if conexion is None:
            return []

        lista = []

        try:
            cursor = conexion.cursor(dictionary=True)

            cursor.callproc("VISTA_Resultado2Equipos", (fase, estado))

            for result in cursor.stored_results():
                filas = result.fetchall()

                for fila in filas:
                    partido = Partido(
                        id=fila["ID_PARTIDO"],
                        campo=fila["FK_CAMPO"],
                        fase=fila["FK_FASE"],
                        equipo1=fila["nombreEquipo1"],
                        equipo2=fila["nombreEquipo2"],
                        estado=fila["FK_ESTADO_PARTIDO"]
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

            cursor.callproc("cambiar_campo", (id_partido, nuevo_campo))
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

            cursor.callproc("cambiar_estado_partido",
                            (id_partido, nuevo_estado))

            conexion.commit()

        except Exception as e:
            print("Error al actualizar estado:", e)

        finally:
            cursor.close()
            self._conexion_bd.cerrar()

    def obtener_estados_partido(self, id_partido):

        conexion = self._conexion_bd.conectar()
        if conexion is None:
            return []

        lista = []

        try:
            cursor = conexion.cursor(dictionary=True)

            cursor.callproc("VISTA_DatosEstadoPartido", (id_partido,))

            for result in cursor.stored_results():
                resultados = result.fetchall()

            for fila in resultados:
                lista.append({
                    "id": fila["ID_ESTADO_PARTIDO"],
                    "descripcion": fila["descripcion"],
                    "color": fila["color"],
                    "editar_partido": fila["editar_partido"],
                    "editar_puntos": fila["editar_puntos"],
                    "visible": fila["visible"]
                })

        except Exception as e:
            print("Error al obtener estados:", e)

        finally:
            cursor.close()
            self._conexion_bd.cerrar()

        return lista
    
    def obtener_transiciones_estado(self, estado_actual):

        conexion = self._conexion_bd.conectar()
        if conexion is None:
            return []

        lista = []

        try:
            cursor = conexion.cursor(dictionary=True)

            cursor.callproc("VISTA_TransicionEstadoPartido", (estado_actual,))

            for result in cursor.stored_results():
                filas = result.fetchall()

                for fila in filas:
                    lista.append({
                        "id": fila["ID_ESTADO_PARTIDO"],
                        "descripcion": fila["descripcion"]
                    })

        except Exception as e:
            print("Error al obtener transiciones de estado:", e)

        finally:
            cursor.close()
            self._conexion_bd.cerrar()

        return lista
    
    # CREAR PARTIDOS

    def crear_partido(self, fase, campo, lado1, id1, lado2, id2):

        conexion = self._conexion_bd.conectar()
        if conexion is None:
            return

        try:
            cursor = conexion.cursor()

            cursor.callproc(
                "crear_partido2equipos",
                (fase, campo, lado1, id1, lado2, id2)
            )

            conexion.commit()

        except Exception as e:
            print("Error al crear partido:", e)

        finally:
            cursor.close()
            self._conexion_bd.cerrar()
    