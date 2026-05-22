# =============================================================================
# Módulo: juego_cazador.py
# Descripción: Clase JuegoCazador — administra el puntaje y el flujo del juego
# Curso: Programación — UNAD 213023
# =============================================================================

from contrasena import Contrasena
from cofre import Cofre
from excepciones import (
    LongitudInvalidaError,
    DatoNoNumericoError,
    ContrasenaInvalidaError,
    LongitudExcesivaError,
)


class JuegoCazador:
    """
    Clase principal que administra la lógica del juego Cazador de Contraseñas.

    Responsabilidades:
      - Administrar el puntaje acumulado del jugador.
      - Controlar el flujo del juego (rondas).
      - Manejar todas las excepciones del sistema.
      - Conservar el historial de rondas jugadas.

    Aplica los principios de:
      - Encapsulamiento: todos los atributos son privados.
      - Herencia implícita: hereda de object (base de Python).
      - Abstracción: la interfaz solo interactúa con jugar_ronda().
    """

    def __init__(self, nombre_jugador: str = "Cazador"):
        """
        Inicializa el juego con el nombre del jugador.

        Args:
            nombre_jugador (str): Nombre del cazador. Por defecto 'Cazador'.
        """
        self._nombre:    str  = nombre_jugador.strip() or "Cazador"
        self._puntaje:   int  = 0
        self._rondas:    int  = 0
        self._historial: list = []

    # ------------------------------------------------------------------
    # Método principal del juego
    # ------------------------------------------------------------------

    def jugar_ronda(self, longitud_input):

        resultado = {
            "numero_ronda": self._rondas + 1,
            "contrasena": None,
            "cofre": None,
            "puntos_ronda": 0,
            "puntaje_total": self._puntaje,
            "exito": False,
            "mensaje": "",
            "tipo_error": None,
            "error_detalle": None,
        }

        try:

            contrasena_obj = Contrasena(longitud_input)

            valor_generado = contrasena_obj.generar()

            contrasena_obj.validar()

            cofre = Cofre.abrir_cofre_valido()

            resultado["contrasena"] = valor_generado
            resultado["cofre"] = cofre
            resultado["puntos_ronda"] = cofre.puntos
            resultado["exito"] = True

            resultado["mensaje"] = (
                f"✅ Contraseña válida.\n"
                f"{cofre.descripcion_completa()}"
            )

        except (
            DatoNoNumericoError,
            LongitudInvalidaError,
            LongitudExcesivaError,
            ContrasenaInvalidaError
        ) as e:

            cofre = Cofre.abrir_cofre_maldito()

            resultado["contrasena"] = "❌ INVÁLIDA"
            resultado["cofre"] = cofre
            resultado["puntos_ronda"] = cofre.puntos
            resultado["tipo_error"] = type(e).__name__
            resultado["error_detalle"] = str(e)

            resultado["mensaje"] = (
                f"{str(e)}\n"
                f"{cofre.descripcion_completa()}"
            )

        self._puntaje += resultado["puntos_ronda"]

        self._rondas += 1

        resultado["puntaje_total"] = self._puntaje

        self._historial.append(resultado.copy())

        return resultado

    # ------------------------------------------------------------------
    # Métodos de gestión
    # ------------------------------------------------------------------

    def reiniciar(self):
        """Reinicia el puntaje y el historial, conserva el nombre."""
        self._puntaje   = 0
        self._rondas    = 0
        self._historial = []

    def resumen(self) -> str:
        """Retorna un resumen del estado actual del juego."""
        exitosas = sum(1 for r in self._historial if r["exito"])
        fallidas = self._rondas - exitosas
        return (
            f"Jugador: {self._nombre} | "
            f"Puntaje: {self._puntaje} pts | "
            f"Rondas: {self._rondas} "
            f"(✅ {exitosas} exitosas / ❌ {fallidas} fallidas)"
        )

    # ------------------------------------------------------------------
    # Propiedades (encapsulamiento)
    # ------------------------------------------------------------------

    @property
    def nombre(self) -> str:
        """Nombre del jugador."""
        return self._nombre

    @property
    def puntaje(self) -> int:
        """Puntaje acumulado actual."""
        return self._puntaje

    @property
    def rondas(self) -> int:
        """Número total de rondas jugadas."""
        return self._rondas

    @property
    def historial(self) -> list:
        """Copia del historial de rondas (inmutable externamente)."""
        return self._historial.copy()

    # ------------------------------------------------------------------
    # Representación del objeto
    # ------------------------------------------------------------------

    def __str__(self) -> str:
        return self.resumen()

    def __repr__(self) -> str:
        return (
            f"JuegoCazador(nombre='{self._nombre}', "
            f"puntaje={self._puntaje}, rondas={self._rondas})"
        )
