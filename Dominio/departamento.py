class Departamento:
    def __init__(self, nombre):
        self.nombre = nombre
        self.empleados = []

    def agregar_empleado(self, empleado):
        if empleado not in self.empleados:
            self.empleados.append(empleado)
