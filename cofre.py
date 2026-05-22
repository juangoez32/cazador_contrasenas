# =============================================================================
# Módulo: cofre.py
# Descripción: Clase Cofre — representa los cofres del juego
# Curso: Programación — UNAD 213023
# =============================================================================

import random


class Cofre:
    """
    Clase que representa los cofres del juego Cazador de Contraseñas.

    Aplica los principios de:
      - Encapsulamiento: atributos privados con prefijo _.
      - Polimorfismo / Factory Methods: métodos de clase que crean
        instancias de distintos tipos según el contexto del juego.
      - Abstracción: el juego interactúa con el cofre sin saber
        exactamente cómo se determina su tipo.

    Tipos de cofre y sus puntos:
        ┌─────────────┬──────────┐
        │ Tipo        │ Puntos   │
        ├─────────────┼──────────┤
        │ Común       │ +10 pts  │
        │ Raro        │ +25 pts  │
        │ Legendario  │ +50 pts  │
        │ Maldito     │ –20 pts  │
        └─────────────┴──────────┘
    """

    # --- Atributos de clase (compartidos por todas las instancias) ---

    # Puntos asignados a cada tipo de cofre
    TIPOS: dict[str, int] = {
        "Común":      10,
        "Raro":       25,
        "Legendario": 50,
        "Maldito":   -20,
    }

    # Emojis para la representación visual en la interfaz
    EMOJIS: dict[str, str] = {
        "Común":      "📦",
        "Raro":       "💎",
        "Legendario": "👑",
        "Maldito":    "💀",
    }

    # Colores hexadecimales para la interfaz gráfica
    COLORES: dict[str, str] = {
        "Común":      "#aaaaaa",
        "Raro":       "#3498db",
        "Legendario": "#f0a500",
        "Maldito":    "#e74c3c",
    }

    # Probabilidades ponderadas para contraseñas VÁLIDAS:
    # Común 50% | Raro 30% | Legendario 20%
    _PROBABILIDADES_VALIDO: list[str] = (
        ["Común"] * 5 +
        ["Raro"]  * 3 +
        ["Legendario"] * 2
    )

    # ------------------------------------------------------------------
    # Constructor
    # ------------------------------------------------------------------

    def __init__(self, tipo: str):
        """
        Crea una instancia de Cofre del tipo especificado.

        Args:
            tipo (str): Tipo del cofre. Debe ser una clave válida de TIPOS.

        Raises:
            ValueError: Si el tipo no es reconocido.
        """
        if tipo not in self.TIPOS:
            tipos_validos = list(self.TIPOS.keys())
            raise ValueError(
                f"Tipo de cofre inválido: '{tipo}'. "
                f"Opciones válidas: {tipos_validos}"
            )

        self._tipo:   str = tipo
        self._puntos: int = self.TIPOS[tipo]
        self._emoji:  str = self.EMOJIS[tipo]
        self._color:  str = self.COLORES[tipo]

    # ------------------------------------------------------------------
    # Métodos de clase (Factory Methods — polimorfismo)
    # ------------------------------------------------------------------

    @classmethod
    def abrir_cofre_valido(cls) -> "Cofre":
        """
        Crea un cofre aleatorio para una contraseña VÁLIDA.
        La selección usa probabilidades ponderadas:
          50% Común | 30% Raro | 20% Legendario.

        Returns:
            Cofre: instancia de cofre positivo (Común, Raro o Legendario).
        """
        tipo_elegido = random.choice(cls._PROBABILIDADES_VALIDO)
        return cls(tipo_elegido)

    @classmethod
    def abrir_cofre_maldito(cls) -> "Cofre":
        """
        Crea un cofre Maldito para una contraseña INVÁLIDA.

        Returns:
            Cofre: instancia de cofre de tipo 'Maldito' (−20 pts).
        """
        return cls("Maldito")

    # ------------------------------------------------------------------
    # Métodos de instancia
    # ------------------------------------------------------------------

    def descripcion_corta(self) -> str:
        """
        Retorna una descripción corta con emoji, tipo y puntos.

        Returns:
            str: Ej: '💎 Cofre Raro (+25 pts)'
        """
        signo = "+" if self._puntos > 0 else ""
        return f"{self._emoji} Cofre {self._tipo} ({signo}{self._puntos} pts)"

    def descripcion_completa(self) -> str:
        """
        Retorna una descripción completa del cofre abierto.

        Returns:
            str: Descripción con acción y puntos obtenidos.
        """
        signo  = "+" if self._puntos > 0 else ""
        accion = "¡Ganaste" if self._puntos > 0 else "¡Perdiste"
        return (
            f"{self._emoji} ¡Abriste un Cofre {self._tipo}!\n"
            f"{accion} {signo}{self._puntos} puntos!"
        )

    # ------------------------------------------------------------------
    # Propiedades (encapsulamiento)
    # ------------------------------------------------------------------

    @property
    def tipo(self) -> str:
        """Tipo del cofre (Común, Raro, Legendario, Maldito)."""
        return self._tipo

    @property
    def puntos(self) -> int:
        """Puntos que otorga este cofre (puede ser negativo)."""
        return self._puntos

    @property
    def emoji(self) -> str:
        """Emoji representativo del cofre."""
        return self._emoji

    @property
    def color(self) -> str:
        """Color hexadecimal para la interfaz."""
        return self._color

    # ------------------------------------------------------------------
    # Representación del objeto
    # ------------------------------------------------------------------

    def __str__(self) -> str:
        return self.descripcion_corta()

    def __repr__(self) -> str:
        return f"Cofre(tipo='{self._tipo}', puntos={self._puntos})"
