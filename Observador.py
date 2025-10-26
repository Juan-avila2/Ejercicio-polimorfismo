class Observador:
    def actualizar(self, sujeto, atributo, valor):
        print(f"[Notificación] {sujeto.__class__.__name__}: '{atributo}' cambió a '{valor}'")
