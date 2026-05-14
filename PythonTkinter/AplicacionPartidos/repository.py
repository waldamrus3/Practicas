from database import Database

class Repository:

    def __init__(self):
        self.db = Database()

    def listar_partidos(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()

        cursor.callproc("sp_listar_partidos")

        columnas = []
        datos = []

        for result in cursor.stored_results():
            columnas = [desc[0] for desc in result.description]
            datos = result.fetchall()

        conn.close()

        return columnas, datos
