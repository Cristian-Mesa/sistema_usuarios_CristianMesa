def validar_nombre(nombre: str) -> str:
    """Comprueba que el nombre no esté vacío ni lleno de espacios."""
    nombre_limpio = nombre.strip()
    if not nombre_limpio:
        raise ValueError("El nombre no puede estar vacío.")
    return nombre_limpio

def validar_edad(edad_str: str) -> int:
    """Convierte la edad a entero y valida que esté en un rango lógico."""
    try:
        edad = int(edad_str)
        if edad <= 0 or edad > 120:
            raise ValueError("La edad debe ser un número entero entre 1 y 120.")
        return edad
    except ValueError as err:
        if "invalid literal" in str(err):
            raise ValueError("La edad ingresada debe ser un número válido.")
        raise err