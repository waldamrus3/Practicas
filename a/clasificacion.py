class ClasificacionEquipo:

    def __init__(self, posicion, id_equipo, nombre, fase,
                 programado, publicado, en_juego, finalizado,
                 puntos, puntos_resto):

        self.posicion = posicion
        self.id = id_equipo
        self.nombre = nombre
        self.fase = fase

        self.programado = programado
        self.publicado = publicado
        self.en_juego = en_juego
        self.finalizado = finalizado

        self.puntos = puntos

        self.puntos_resto = puntos_resto