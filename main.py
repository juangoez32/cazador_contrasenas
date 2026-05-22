# =============================================================================
# Archivo: main.py
# Descripción: Punto de entrada del juego "Cazador de Contraseñas"
#
# Estructura del proyecto:
#   main.py          ← Punto de entrada (este archivo)
#   excepciones.py   ← Excepciones personalizadas del sistema
#   contrasena.py    ← Clase Contraseña (genera y valida contraseñas)
#   cofre.py         ← Clase Cofre (tipos de cofres y puntos)
#   juego_cazador.py ← Clase JuegoCazador (lógica del juego)
#   interfaz.py      ← Interfaz gráfica con tkinter
#
# Cómo ejecutar:
#   uv run main.py
#   — o —
#   python main.py
#
# Curso: Programación — UNAD 213023
# =============================================================================

import tkinter as tk
from interfaz import InterfazJuego


def main():
    """
    Función principal del programa.
    Crea la ventana de tkinter y lanza la interfaz del juego.
    """
    root = tk.Tk()
    app = InterfazJuego(root)   # Instancia la interfaz (la llama al __init__)
    root.mainloop()             # Bucle principal de eventos de tkinter


# Solo se ejecuta si el archivo es llamado directamente (no importado)
if __name__ == "__main__":
    main()
