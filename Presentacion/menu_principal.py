from Aplicacion.gestor_empleados import GestorEmpleados
from Aplicacion.gestor_departamentos import GestorDepartamentos
from Aplicacion.gestor_proyectos import GestorProyectos
from Aplicacion.gestor_informes import GestorInformes
from Persistencia.repositorio_general import RepositorioGeneral

import os
import platform


def limpiar_pantalla():
    try:
        if platform.system() == "Windows":
            os.system("cls")
        else:
            os.system("clear")
    except Exception:
        # Fallback: imprime nuevas líneas
        print("\n" * 50)


class MenuPrincipal:
    def __init__(self, repo=None):
        self.repo = repo or RepositorioGeneral()
        self.gestor_empleados = GestorEmpleados(self.repo)
        self.gestor_departamentos = GestorDepartamentos(self.repo)
        self.gestor_proyectos = GestorProyectos(self.repo)
        self.gestor_informes = GestorInformes(self.repo)

    def mostrar_menu(self):
        while True:
            print("\n===== MENÚ PRINCIPAL =====")
            print("1. Gestionar empleados")
            print("2. Gestionar departamentos")
            print("3. Gestionar proyectos")
            print("4. Generar informe")
            print("5. Salir")

            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                self.menu_empleados()
            elif opcion == "2":
                self.menu_departamentos()
            elif opcion == "3":
                self.menu_proyectos()
            elif opcion == "4":
                self.gestor_informes.generar_informe_general()
            elif opcion == "5":
                print("Saliendo del sistema...")
                break
            else:
                print("Opción inválida.")

    def menu_empleados(self):
        while True:
            print("\n--- MENÚ EMPLEADOS ---")
            print("1. Registrar empleado")
            print("2. Listar empleados")
            print("3. Registrar tiempo trabajado")
            print("4. Volver al menú principal")

            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                rut = input("RUT: ")
                nombre = input("Nombre: ")
                salario = float(input("Salario: "))
                self.gestor_empleados.registrar_empleado(rut, nombre, salario)
            elif opcion == "2":
                self.gestor_empleados.mostrar_empleados()
            elif opcion == "3":
                rut = input("RUT empleado: ")
                horas = float(input("Horas trabajadas: "))
                descripcion = input("Descripción de la tarea: ")
                self.gestor_empleados.registrar_tiempo(rut, horas, descripcion)
            elif opcion == "4":
                limpiar_pantalla()
                break
            else:
                print("Opción inválida.")

    def menu_departamentos(self):
        while True:
            print("\n--- MENÚ DEPARTAMENTOS ---")
            print("1. Crear departamento")
            print("2. Listar departamentos")
            print("3. Volver al menú principal")

            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                nombre = input("Nombre del departamento: ")
                self.gestor_departamentos.crear_departamento(nombre)
            elif opcion == "2":
                self.gestor_departamentos.mostrar_departamentos()
            elif opcion == "3":
                limpiar_pantalla()
                break
            else:
                print("Opción inválida.")

    def menu_proyectos(self):
        while True:
            print("\n--- MENÚ PROYECTOS ---")
            print("1. Crear proyecto")
            print("2. Listar proyectos")
            print("3. Volver al menú principal")

            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                nombre = input("Nombre del proyecto: ")
                self.gestor_proyectos.crear_proyecto(nombre)
            elif opcion == "2":
                self.gestor_proyectos.mostrar_proyectos()
            elif opcion == "3":
                limpiar_pantalla()
                break
            else:
                print("Opción inválida.")
