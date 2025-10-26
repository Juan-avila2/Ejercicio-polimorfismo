from Observable import Observable

class Animal(Observable):
    def __init__(self, especie, edad):
        super().__init__()
        self.especie = especie
        self.edad = edad
        self._estado_animo = "tranquilo"

    def pedir_comida(self):
        pass

    def asustarse(self):
        pass

    def hablar(self):
        pass

    def describeme(self):
        print("Soy un", type(self).__name__)

    @property
    def estado_animo(self):
        return self._estado_animo

    @estado_animo.setter
    def estado_animo(self, nuevo_estado):
        self._estado_animo = nuevo_estado
        self.notificar_observadores("estado_animo", nuevo_estado)


