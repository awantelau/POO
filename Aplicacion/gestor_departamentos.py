from Dominio.departamento import Departamento

class GestorDepartamentos:
    def __init__(self, repo):
        self.repo = repo

    def crear_departamento(self, nombre):
        departamento = Departamento(nombre)
        self.repo.agregar_departamento(departamento)
        print(f"✅ Departamento '{nombre}' creado correctamente.")

    def mostrar_departamentos(self):
        departamentos = self.repo.listar_departamentos()
        if not departamentos:
            print("No hay departamentos registrados.")
            return
        for d in departamentos:
            print(f"- {d.nombre} ({len(d.empleados)} empleados)")
