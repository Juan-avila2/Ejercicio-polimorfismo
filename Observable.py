class Observable:
    def __init__(self):
        self._observadores = []

    def agregar_observador(self, observador):
        self._observadores.append(observador)

    def notificar_observadores(self, atributo, valor):
        for obs in self._observadores:
            obs.actualizar(self, atributo, valor)
