class Equipo:

    def __init__(self, posicion, id, nombre, fase,
                 programado, publicado, enJuego,
                 finalizado, puntos, puntosResto):

        self.posicion = posicion
        self.id = id
        self.nombre = nombre
        self.fase = fase
        self.programado = programado
        self.publicado = publicado
        self.enJuego = enJuego
        self.finalizado = finalizado
        self.puntos = puntos
        self.puntosResto = puntosResto

    def __str__(self):
        return f"{self.posicion} - {self.nombre}"