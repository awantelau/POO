class Informe:
    def __init__(self, empleados, proyectos):
        self.empleados = empleados
        self.proyectos = proyectos

    def generar_informe_general(self):
        texto = "\n===== INFORME GENERAL =====\n"
        texto += "\n-- Empleados --\n"
        for e in self.empleados:
            texto += f"{e.nombre} ({e.rut}) - ${e.salario}\n"
        texto += "\n-- Proyectos --\n"
        for p in self.proyectos:
            texto += f"{p.nombre} - Empleados asignados: {len(p.empleados)}\n"
        return texto
