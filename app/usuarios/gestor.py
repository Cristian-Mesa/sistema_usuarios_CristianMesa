from app.usuarios.validaciones import validar_nombre, validar_edad

# Lista en memoria para almacenar los usuarios de la sesión
usuarios = []

def registrar_usuario(nombre: str, edad_str: str) -> dict:
    """Valida los datos de entrada y agrega un nuevo usuario a la lista."""
    nombre_validado = validar_nombre(nombre)
    edad_validada = validar_edad(edad_str)
    
    nuevo_usuario = {
        "id": len(usuarios) + 1,
        "nombre": nombre_validado,
        "edad": edad_validada
    }
    
    usuarios.append(nuevo_usuario)
    return nuevo_usuario

def listar_usuarios() -> list:
    """Devuelve la lista completa de usuarios."""
    return usuarios

def buscar_usuario_por_nombre(nombre: str) -> list:
    """Busca usuarios cuyo nombre coincida o contenga la cadena de búsqueda."""
    busqueda = nombre.strip().lower()
    if not busqueda:
        raise ValueError("El término de búsqueda no puede estar vacío.")
    
    coincidencias = [u for u in usuarios if busqueda in u["nombre"].lower()]
    return coincidencias