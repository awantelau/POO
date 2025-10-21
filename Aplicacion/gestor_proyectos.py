from Dominio.proyecto import Proyecto

class GestorProyectos:
    def __init__(self, repo):
        self.repo = repo

    def crear_proyecto(self, nombre):
        proyecto = Proyecto(nombre)
        self.repo.agregar_proyecto(proyecto)
        print(f"Proyecto '{nombre}' creado correctamente.")

    def mostrar_proyectos(self):
        proyectos = self.repo.listar_proyectos()
        if not proyectos:
            print("No hay proyectos registrados.")
            return
        for p in proyectos:
            print(f"- {p.nombre} ({len(p.empleados)} empleados asignados)")
