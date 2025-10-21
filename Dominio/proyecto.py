from datetime import datetime

class Proyecto:
    def __init__(self, nombre, fecha_inicio=None):
        self.nombre = nombre
        self.fecha_inicio = fecha_inicio or datetime.now()
        self.empleados = []

    def asignar_empleado(self, empleado):
        if empleado not in self.empleados:
            self.empleados.append(empleado)
