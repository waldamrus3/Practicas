import mysql.connector as myc

class ConexionBD:

    def __init__(self):
        self._host = "192.168.76.108"
        self._usuario = "partido"
        self._password = "partido"
        self._database = "aularobo_eurobot"
        self._conexion = None

    def conectar(self):
        try:
            self._conexion = myc.connect(
                host=self._host,
                user=self._usuario,
                password=self._password,
                database=self._database
            )
            return self._conexion

        except myc.Error as e:
            print("Error al conectar con la base de datos:", e)
            return None

    def cerrar(self):
        if self._conexion and self._conexion.is_connected():
            self._conexion.close()
