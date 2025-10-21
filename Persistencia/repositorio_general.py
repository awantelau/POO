from Dominio.empleado import Empleado
from Dominio.departamento import Departamento
from Dominio.proyecto import Proyecto

class RepositorioGeneral:
    def __init__(self):
        self.empleados = []
        self.departamentos = []
        self.proyectos = []

    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)

    def buscar_empleado(self, rut):
        return next((e for e in self.empleados if e.rut == rut), None)

    def listar_empleados(self):
        return self.empleados

    def agregar_departamento(self, departamento):
        self.departamentos.append(departamento)

    def listar_departamentos(self):
        return self.departamentos

    def agregar_proyecto(self, proyecto):
        self.proyectos.append(proyecto)

    def listar_proyectos(self):
        return self.proyectos
