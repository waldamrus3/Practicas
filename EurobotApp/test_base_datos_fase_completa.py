'''
Created on 22 sept 2023

Módulo para chequear el funcionamiento completo de la base de datos para una
competición completa, desde la fase clasificatoria hasta las eliminatorias.
'''

import json
import random
import mariadb

HOST = "192.168.76.108"
USER = "partido"
PASSWORD = "partido"
DATABASE = "eurobot_TEST"

print("Conectando a %s - %s" % (DATABASE, HOST))
try:
    conexion = mariadb.connect(
        user=USER, password=PASSWORD, host=HOST, database=DATABASE, autocommit=True)
except mariadb.Error as e:
    print("Error al conectar a la base de datos %s - %s. Error: %s" %
          (DATABASE, HOST, e))
    exit()

print("Conectado a la base de datos %s - %s" % (DATABASE, HOST))
cursor = conexion.cursor(dictionary=True)
# Comprobamos el total de equipos disponibles.
cursor.execute("SELECT COUNT(*) AS total FROM Equipo")
total = cursor.fetchone()
print("Total equipos: ", total["total"])
# y el total de equipos que están homologados.
cursor.execute("SELECT COUNT(*) AS total FROM Equipo WHERE homologado")
total = cursor.fetchone()
print("Total homologados: ", total["total"])

# Podemos probar a deshomologar equipos para hacer competiciones con un número
# distinto de equipos. Importante probar con:
# Número impar de equuipos.
# Número par y múltipo de 4.
# Número par y no múltiplo de 4.
# En todos los casos, comprobar que no hay dos partidos repetidos, es decir,
# con los mismos equipos.
cursor.execute(
    "UPDATE Equipo SET homologado = FALSE WHERE ID_EQUIPO = %s" % 1)
cursor.execute("SELECT COUNT(*) AS total FROM Equipo WHERE homologado")
total = cursor.fetchone()
print("Total homologados: ", total["total"])

# Eliminamos todos los partidos que quedaran de pruebas anteriores.
cursor.execute("SELECT ID_PARTIDO FROM Partido")
partidos = cursor.fetchall()
for partido in partidos:
    cursor.callproc("DEBUG_borrar_partido", (partido["ID_PARTIDO"],))

# Comenzamos a puntuar los partidos.
# para ello, cogemos todos los lados que forman el partido (normalmente será el
# 1 y el 2, pero lo recogemos de la tabla por si cambia).
cursor.execute("SELECT ID_LADO FROM Partido_Lado")
lados = cursor.fetchall()
lados = [l["ID_LADO"] for l in lados]
# Y cogemos también los resultados existentes. En este caso, el principal es el
# de menor valor, y el resto son criterios de desempate. En general, el de
# menor valor será el 1 o el 0. Para ello, hay que consultar la tabla.
cursor.execute("SELECT ID_RESULTADO FROM General_Resultado")
resultados = cursor.fetchall()
resultados = [r["ID_RESULTADO"] for r in resultados]

# Para los campos, hacemos lo mismo, pero para pasarlo a las funciones que
# crear los partidos, tenemos que construir un json, ya que es la propia
# función de la base de datos la que alterna entre los distintos campos
# disponibles.
cursor.execute("SELECT ID_CAMPO FROM General_Campo")
campos = cursor.fetchall()
campos = [{"campo": c["ID_CAMPO"]} for c in campos]

campos_json = json.dumps(campos)

################################################################################
################################################################################
# Generamos una primera ronda de 2 partidos.
# En este punto, podemos comprobar que sólo genera los partidos para las fases
# que son del tipo "clasificacion" (ver tabla General_Fase.
cursor.callproc("crear_rondas2equipos", (1, campos_json, 3))
# Aquí podemos comprobar todos los partidos generados. Tiene que haber tantos
# como equipos, ya que si generamos para dos partidos por equipo, el total debe
# ser igual al numero de partidos, aunque el número de equipos sea impar.
# Comprobamos que la vista "Partido2Equipos" si muestra todos los partidos,
# pero la vista "Resultado2Equipos" no muestra nada, porque todavía no están
# publicados.
cursor.execute("SELECT COUNT(*) AS total FROM VistaPartido_Partido2Equipos")
total = cursor.fetchone()
print("Total partidos generados: ", total["total"])
cursor.execute("SELECT COUNT(*) AS total FROM VistaPartido_Resultado2Equipos")
total = cursor.fetchone()
print("Total partidos publicados: ", total["total"])

# Publicamos todos los partidos.Ver tabla Partido_EstadoPartido.
cursor.execute(
    "UPDATE Partido SET FK_ESTADO_PARTIDO = 2 WHERE FK_ESTADO_PARTIDO = 1")
# Y comprobamos que ahora si se ven todos los partidos.
cursor.execute("SELECT COUNT(*) AS total FROM VistaPartido_Resultado2Equipos")
total = cursor.fetchone()
print("Total partidos publicados: ", total["total"])

cursor.execute("SELECT ID_PARTIDO FROM Partido WHERE FK_ESTADO_PARTIDO = 2")
partidos = cursor.fetchall()
partidos = [p["ID_PARTIDO"] for p in partidos]
for partido in partidos:
    # Es necesario poner el partido en juego para que pueda puntuarse.
    cursor.execute(
        "UPDATE Partido SET FK_ESTADO_PARTIDO = 7 WHERE ID_PARTIDO = %s" %
        partido)
    cursor.execute(
        "UPDATE Partido SET FK_ESTADO_PARTIDO = 3 WHERE ID_PARTIDO = %s" %
        partido)
    for lado in lados:
        for resultado in resultados:
            puntos = random.randint(1, 20)
            cursor.callproc("DEBUG_puntuar_partido",
                            (partido, lado, resultado, puntos))
    # Finalizamos el partido para que la puntuación se refleje en la vista de
    # clasificación.
    cursor.execute(
        "UPDATE Partido SET FK_ESTADO_PARTIDO = 4 WHERE ID_PARTIDO = %s" %
        partido)

################################################################################
################################################################################
# Generamos una segunda ronda de 2 partidos.
cursor.callproc("crear_rondas2equipos", (1, campos_json, 3))
cursor.execute("SELECT COUNT(*) AS total FROM VistaPartido_Partido2Equipos")
total = cursor.fetchone()
print("Total partidos generados: ", total["total"])
cursor.execute("SELECT COUNT(*) AS total FROM VistaPartido_Resultado2Equipos")
total = cursor.fetchone()
print("Total partidos publicados: ", total["total"])
cursor.execute(
    "UPDATE Partido SET FK_ESTADO_PARTIDO = 2 WHERE FK_ESTADO_PARTIDO = 1")
cursor.execute("SELECT COUNT(*) AS total FROM VistaPartido_Resultado2Equipos")
total = cursor.fetchone()
print("Total partidos publicados: ", total["total"])
cursor.execute("SELECT ID_PARTIDO FROM Partido WHERE FK_ESTADO_PARTIDO = 2")
partidos = cursor.fetchall()
partidos = [p["ID_PARTIDO"] for p in partidos]
for partido in partidos:
    cursor.execute(
        "UPDATE Partido SET FK_ESTADO_PARTIDO = 7 WHERE ID_PARTIDO = %s" %
        partido)
    cursor.execute(
        "UPDATE Partido SET FK_ESTADO_PARTIDO = 3 WHERE ID_PARTIDO = %s" %
        partido)
    for lado in lados:
        for resultado in resultados:
            puntos = random.randint(1, 20)
            cursor.callproc("DEBUG_puntuar_partido",
                            (partido, lado, resultado, puntos))
    cursor.execute(
        "UPDATE Partido SET FK_ESTADO_PARTIDO = 4 WHERE ID_PARTIDO = %s" %
        partido)

################################################################################
################################################################################
cursor.callproc("DEBUG_borrar_eliminatoria", (2,))
cursor.callproc("crear_eliminatorias2equipos", (1, 2, 16, campos_json, 3))
cursor.execute(
    "SELECT ID_PARTIDO FROM Partido WHERE FK_ESTADO_PARTIDO = 2")
partidos = cursor.fetchall()
partidos = [p["ID_PARTIDO"] for p in partidos]
for partido in partidos:
    cursor.execute(
        "UPDATE Partido SET FK_ESTADO_PARTIDO = 7 WHERE ID_PARTIDO = %s" %
        partido)
    cursor.execute(
        "UPDATE Partido SET FK_ESTADO_PARTIDO = 3 WHERE ID_PARTIDO = %s" %
        partido)
    for lado in lados:
        for resultado in resultados:
            puntos = random.randint(1, 20)
            cursor.callproc("DEBUG_puntuar_partido",
                            (partido, lado, resultado, puntos))
    cursor.execute(
        "UPDATE Partido SET FK_ESTADO_PARTIDO = 4 WHERE ID_PARTIDO = %s" %
        partido)
    cursor.callproc("crear_siguiente_ronda_eliminatoria")

print("Fin test base de datos.")
