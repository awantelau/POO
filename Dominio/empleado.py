class Empleado:
    def __init__(self, rut, nombre, salario):
        self.rut = rut
        self.nombre = nombre
        self.salario = salario
        self.departamento = None
        self.proyectos = []
        self.registros_tiempo = []

    def asignar_departamento(self, departamento):
        self.departamento = departamento

    def asignar_proyecto(self, proyecto):
        if proyecto not in self.proyectos:
            self.proyectos.append(proyecto)

    def registrar_tiempo(self, registro):
        self.registros_tiempo.append(registro)
