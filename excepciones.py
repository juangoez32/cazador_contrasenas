# =============================================================================
# Módulo: excepciones.py
# Descripción: Excepciones personalizadas para el juego Cazador de Contraseñas
# Curso: Programación — UNAD 213023
# =============================================================================


class LongitudInvalidaError(Exception):
    """
    Excepción lanzada cuando la longitud ingresada es menor a 8 caracteres.
    Hereda directamente de Exception (excepción personalizada).
    """
    def __init__(self, longitud: int):
        self.longitud = longitud
        mensaje = (
            f"❌ Longitud inválida: {longitud}. "
            f"El mínimo permitido es 8 caracteres."
        )
        super().__init__(mensaje)


class DatoNoNumericoError(Exception):
    """
    Excepción lanzada cuando el usuario ingresa un valor que no es
    un número entero (por ejemplo letras o caracteres especiales).
    """
    def __init__(self, dato: str):
        self.dato = dato
        mensaje = (
            f"❌ El valor '{dato}' no es numérico. "
            f"Debes ingresar un número entero (ej: 10)."
        )
        super().__init__(mensaje)


class LongitudExcesivaError(Exception):
    """
    Excepción lanzada cuando la longitud solicitada supera el total
    de caracteres únicos disponibles en el pool de generación.
    """
    def __init__(self, longitud: int, maximo: int):
        self.longitud = longitud
        self.maximo = maximo
        mensaje = (
            f"❌ Longitud {longitud} excede el máximo posible de "
            f"{maximo} caracteres únicos disponibles."
        )
        super().__init__(mensaje)


class ContrasenaInvalidaError(Exception):
    """
    Excepción lanzada cuando una contraseña no cumple
    alguno de los requisitos establecidos por el juego.
    """
    def __init__(self, razon: str):
        self.razon = razon
        mensaje = f"⚠️ Contraseña inválida: {razon}"
        super().__init__(mensaje)
