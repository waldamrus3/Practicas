import random
from datetime import datetime, timedelta

class FakeRepository:

    def listar_partidos(self):
        equipos = [
            "Madrid", "Barcelona", "Sevilla",
            "Valencia", "Betis", "Villarreal",
            "Real Sociedad", "Athletic"
        ]

        datos = []
        fecha_base = datetime.today()

        for i in range(1, 11):
            local = random.choice(equipos)
            visitante = random.choice([e for e in equipos if e != local])

            datos.append((
                i,
                (fecha_base - timedelta(days=i)).strftime("%Y-%m-%d"),
                local,
                visitante,
                random.randint(0, 4),
                random.randint(0, 4)
            ))

        columnas = ["ID", "Fecha", "Local", "Visitante", "Goles L", "Goles V"]

        return columnas, datos
