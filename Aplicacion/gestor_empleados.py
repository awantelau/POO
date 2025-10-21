from Dominio.empleado import Empleado
from Dominio.registro_tiempo import RegistroTiempo
from Persistencia.repositorio_general import RepositorioGeneral

class GestorEmpleados:
    def __init__(self, repo=None):
        self.repo = repo or RepositorioGeneral()

    def registrar_empleado(self, rut, nombre, salario):
        if self.repo.buscar_empleado(rut):
            print("El empleado ya existe.")
            return False
        empleado = Empleado(rut, nombre, salario)
        self.repo.agregar_empleado(empleado)
        print("Empleado registrado correctamente.")
        return True

    def mostrar_empleados(self):
        empleados = self.repo.listar_empleados()
        if not empleados:
            print("No hay empleados registrados.")
            return
        for e in empleados:
            print(f"{e.nombre} - RUT: {e.rut} - ${e.salario}")

    def registrar_tiempo(self, rut, horas, descripcion):
        empleado = self.repo.buscar_empleado(rut)
        if not empleado:
            print("Empleado no encontrado.")
            return
        registro = RegistroTiempo(empleado, horas, descripcion)
        empleado.registrar_tiempo(registro)
        print("✅ Registro de tiempo agregado correctamente.")
