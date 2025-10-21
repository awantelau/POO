from Dominio.informe import Informe

class GestorInformes:
    def __init__(self, repo):
        self.repo = repo

    def generar_informe_general(self):
        informe = Informe(
            self.repo.listar_empleados(),
            self.repo.listar_proyectos()
        )
        print(informe.generar_informe_general())
