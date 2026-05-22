# =============================================================================
# Módulo: contrasena.py
# Descripción: Clase Contraseña — genera y valida contraseñas seguras
# Curso: Programación — UNAD 213023
# =============================================================================

import random
import string

from excepciones import (
    LongitudInvalidaError,
    DatoNoNumericoError,
    ContrasenaInvalidaError,
    LongitudExcesivaError,
)


class Contrasena:
    """
    Clase encargada de GENERAR y VALIDAR contraseñas seguras.

    Aplica los principios de:
      - Encapsulamiento: atributos privados con prefijo _.
      - Abstracción: oculta la lógica interna de generación.

    Atributos de clase:
        CARACTERES_ESPECIALES (str): Caracteres especiales permitidos.

    Atributos de instancia (privados):
        _longitud (int): Longitud deseada de la contraseña.
        _valor (str | None): Contraseña generada (None si no se ha generado).
        _es_valida (bool): Indica si la contraseña pasó la validación.
    """

    # Lista oficial de caracteres especiales según la guía
    CARACTERES_ESPECIALES = "¿¡?=)(/¨*+-%&$#!"

    def __init__(self, longitud_input):
        """
        Constructor de Contraseña.

        Args:
            longitud_input: Longitud deseada. Puede venir como str o int.

        Raises:
            DatoNoNumericoError: Si el valor no puede convertirse a entero.
            LongitudInvalidaError: Si la longitud es menor a 8.
        """
        self._longitud: int = self._validar_longitud(longitud_input)
        self._valor: str | None = None
        self._es_valida: bool = False

    # ------------------------------------------------------------------
    # Métodos privados (lógica interna)
    # ------------------------------------------------------------------

    def _validar_longitud(self, longitud_input) -> int:
        """Convierte y valida que la longitud sea un entero >= 8."""
        try:
            longitud = int(longitud_input)
        except (ValueError, TypeError):
            raise DatoNoNumericoError(str(longitud_input))

        if longitud < 8:
            raise LongitudInvalidaError(longitud)

        return longitud

    def _construir_pool(self) -> tuple[list, list, list, list, list]:
        """
        Construye el pool completo de caracteres disponibles,
        separados por categoría para garantizar los requisitos.

        Returns:
            Tupla con (pool_total, mayúsculas, minúsculas, dígitos, especiales)
        """
        mayusculas = list(string.ascii_uppercase)       # 26 chars
        minusculas = list(string.ascii_lowercase)       # 26 chars
        digitos    = list(string.digits)                # 10 chars
        especiales = list(self.CARACTERES_ESPECIALES)   # 16 chars

        # Pool unificado sin duplicados (set garantiza unicidad)
        pool_total = list(set(mayusculas + minusculas + digitos + especiales))

        return pool_total, mayusculas, minusculas, digitos, especiales

    # ------------------------------------------------------------------
    # Métodos públicos
    # ------------------------------------------------------------------

    def generar(self) -> str:
        """
        Genera una contraseña aleatoria que cumple TODOS los requisitos:
          ✅ Longitud definida por el usuario (mínimo 8).
          ✅ Al menos 1 mayúscula, 1 minúscula, 1 dígito, 1 especial.
          ✅ Sin caracteres repetidos.
          ✅ Orden completamente aleatorio (sin patrón predecible).

        Returns:
            str: La contraseña generada.

        Raises:
            LongitudExcesivaError: Si la longitud supera los caracteres únicos disponibles.
        """
        pool_total, mayusculas, minusculas, digitos, especiales = self._construir_pool()

        maximo_posible = len(pool_total)
        if self._longitud > maximo_posible:
            raise LongitudExcesivaError(self._longitud, maximo_posible)

        # --- Paso 1: Garantizamos un carácter de cada categoría obligatoria ---
        char_may = random.choice(mayusculas)
        char_min = random.choice(minusculas)
        char_dig = random.choice(digitos)
        char_esp = random.choice(especiales)

        obligatorios = [char_may, char_min, char_dig, char_esp]

        # --- Paso 2: Eliminamos los ya seleccionados del pool (evita repetidos) ---
        pool_restante = [c for c in pool_total if c not in obligatorios]

        # --- Paso 3: Completamos hasta la longitud deseada ---
        cantidad_relleno = self._longitud - 4
        relleno = random.sample(pool_restante, cantidad_relleno)

        # --- Paso 4: Mezclamos todo aleatoriamente (sin orden predecible) ---
        todos_los_chars = obligatorios + relleno
        random.shuffle(todos_los_chars)

        self._valor = "".join(todos_los_chars)
        self._es_valida = True
        return self._valor

    def validar(self, contrasena: str = None) -> bool:
        """
        Valida que una contraseña cumpla todos los requisitos.
        Si no se pasa ninguna contraseña, valida self._valor.

        Args:
            contrasena (str, opcional): Contraseña externa a validar.

        Returns:
            bool: True si es válida.

        Raises:
            ContrasenaInvalidaError: Si algún requisito no se cumple.
        """
        pwd = contrasena if contrasena is not None else self._valor

        if not pwd:
            raise ContrasenaInvalidaError("La contraseña está vacía.")

        if len(pwd) < 8:
            raise ContrasenaInvalidaError(
                f"Longitud {len(pwd)} es menor al mínimo de 8 caracteres."
            )

        if not any(c.isupper() for c in pwd):
            raise ContrasenaInvalidaError("Falta al menos una letra MAYÚSCULA.")

        if not any(c.islower() for c in pwd):
            raise ContrasenaInvalidaError("Falta al menos una letra minúscula.")

        if not any(c.isdigit() for c in pwd):
            raise ContrasenaInvalidaError("Falta al menos un número.")

        if not any(c in self.CARACTERES_ESPECIALES for c in pwd):
            raise ContrasenaInvalidaError(
                f"Falta al menos un carácter especial de: {self.CARACTERES_ESPECIALES}"
            )

        # Detección de caracteres repetidos
        chars_repetidos = [c for c in set(pwd) if pwd.count(c) > 1]
        if chars_repetidos:
            raise ContrasenaInvalidaError(
                f"Caracteres repetidos encontrados: {chars_repetidos}"
            )

        return True

    # ------------------------------------------------------------------
    # Propiedades (encapsulamiento — acceso controlado a atributos privados)
    # ------------------------------------------------------------------

    @property
    def valor(self) -> str | None:
        """Retorna el valor de la contraseña generada."""
        return self._valor

    @property
    def longitud(self) -> int:
        """Retorna la longitud configurada."""
        return self._longitud

    @property
    def es_valida(self) -> bool:
        """Indica si la contraseña pasó la validación."""
        return self._es_valida

    # ------------------------------------------------------------------
    # Representación del objeto
    # ------------------------------------------------------------------

    def __str__(self) -> str:
        return (
            f"Contraseña(longitud={self._longitud}, "
            f"valor='{self._valor}', válida={self._es_valida})"
        )

    def __repr__(self) -> str:
        return self.__str__()
