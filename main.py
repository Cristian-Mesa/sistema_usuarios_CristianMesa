import sys
from app.config.settings import APP_NAME, APP_VERSION, ADMIN_USER
from app.usuarios.gestor import (
    registrar_usuario,
    listar_usuarios,
    buscar_usuario_por_nombre,
)

def mostrar_encabezado():
    """Muestra la información de la app cargada desde las variables de entorno."""
    print("=" * 45)
    print(f"   {APP_NAME.upper()} (v{APP_VERSION})")
    print(f"   Administrador del sistema: {ADMIN_USER}")
    print("=" * 45)

def mostrar_menu():
    """Imprime el menú de opciones en pantalla."""
    print("\n--- MENU DE OPCIONES ---")
    print("1. Registrar nuevo usuario")
    print("2. Listar todos los usuarios")
    print("3. Buscar usuario por nombre")
    print("4. Salir")

def opcion_registrar():
    print("\n-- Registrar Usuario --")
    nombre = input("Ingrese el nombre: ")
    edad = input("Ingrese la edad: ")
    try:
        usuario = registrar_usuario(nombre, edad)
        print(f" ¡Usuario registrado con éxito! ID: {usuario['id']}")
    except ValueError as err:
        print(f" Error de validación: {err}")

def opcion_listar():
    print("\n-- Lista de Usuarios --")
    lista = listar_usuarios()
    if not lista:
        print("⚠️ No hay usuarios registrados actualmente.")
        return
    
    for u in lista:
        print(f"ID: {u['id']} | Nombre: {u['nombre']} | Edad: {u['edad']}")

def opcion_buscar():
    print("\n-- Buscar Usuario --")
    criterio = input("Ingrese el nombre a buscar: ")
    try:
        resultados = buscar_usuario_por_nombre(criterio)
        if not resultados:
            print(" No se encontraron usuarios con ese nombre.")
            return
        
        print(f" Resultados encontrados ({len(resultados)}):")
        for u in resultados:
            print(f"ID: {u['id']} | Nombre: {u['nombre']} | Edad: {u['edad']}")
    except ValueError as err:
        print(f" Error: {err}")

def ejecutar():
    mostrar_encabezado()
    
    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opción (1-4): ").strip()
        
        if opcion == "1":
            opcion_registrar()
        elif opcion == "2":
            opcion_listar()
        elif opcion == "3":
            opcion_buscar()
        elif opcion == "4":
            print(f"\n¡Gracias por usar {APP_NAME}! Hasta luego ")
            sys.exit(0)
        else:
            print(" Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    ejecutar()