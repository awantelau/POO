from datetime import datetime

class RegistroTiempo:
    def __init__(self, empleado, horas, descripcion):
        self.empleado = empleado
        self.horas = horas
        self.descripcion = descripcion
        self.fecha = datetime.now()
