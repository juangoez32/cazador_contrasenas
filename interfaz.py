# =============================================================================
# Módulo: interfaz.py
# Descripción: Interfaz gráfica del juego con tkinter
# Curso: Programación — UNAD Juan Goez UNAD 213023_94
# =============================================================================

import tkinter as tk

from tkinter import messagebox


from juego_cazador import JuegoCazador


# =============================================================================
# Paleta de colores (estilo oscuro de videojuego)
# =============================================================================
C = {
    "bg_oscuro":  "#0d0d1a",   # Fondo principal
    "bg_panel":   "#1a1a2e",   # Fondo de paneles
    "bg_card":    "#16213e",   # Fondo de tarjetas/entradas
    "oro":        "#f0a500",   # Color principal / títulos
    "verde":      "#00d4aa",   # Éxito / puntos positivos
    "rojo":       "#e74c3c",   # Error / puntos negativos
    "azul":       "#3498db",   # Cofre Raro
    "morado":     "#9b59b6",   # Acento
    "texto":      "#e0e0e0",   # Texto general
    "gris":       "#7f8c8d",   # Texto secundario
    "borde":      "#2c2c4a",   # Bordes de paneles
}


class InterfazJuego:
    """
    Clase que gestiona toda la interfaz gráfica del juego.

    Pantallas:
      1. Pantalla de inicio: ingreso de nombre del jugador.
      2. Pantalla de juego: controles, resultado y historial.

    Atributos:
        root (tk.Tk): Ventana principal de tkinter.
        juego (JuegoCazador): Instancia del juego activo.
    """

    def __init__(self, root: tk.Tk):
        self.root = root
        self.juego: JuegoCazador | None = None
        self._configurar_ventana()
        self._mostrar_pantalla_inicio()

    # ==========================================================================
    # Configuración de ventana
    # ==========================================================================

    def _configurar_ventana(self):
        """Configura título, tamaño, color y posición de la ventana."""
        self.root.title("🗝️ Cazador de Contraseñas — Juan Goez UNAD 213023_94")
        self.root.geometry("920x660")
        self.root.configure(bg=C["bg_oscuro"])
        self.root.resizable(False, False)

        # Centrar la ventana en la pantalla
        self.root.update_idletasks()
        w, h = 920, 660
        x = (self.root.winfo_screenwidth()  // 2) - (w // 2)
        y = (self.root.winfo_screenheight() // 2) - (h // 2)
        self.root.geometry(f"{w}x{h}+{x}+{y}")

    def _limpiar_ventana(self):
        """Elimina todos los widgets de la ventana (limpia pantalla)."""
        for widget in self.root.winfo_children():
            widget.destroy()

    # ==========================================================================
    # PANTALLA 1: Inicio / Bienvenida
    # ==========================================================================

    def _mostrar_pantalla_inicio(self):
        """Renderiza la pantalla de bienvenida con ingreso de nombre."""
        self._limpiar_ventana()

        frame = tk.Frame(self.root, bg=C["bg_oscuro"])
        frame.pack(fill="both", expand=True)

        # --- Ícono y título ---
        tk.Label(frame, text="🗝️",
                 font=("Segoe UI Emoji", 56),
                 bg=C["bg_oscuro"], fg=C["oro"]).pack(pady=(35, 0))

        tk.Label(frame, text="CAZADOR DE CONTRASEÑAS",
                 font=("Arial", 26, "bold"),
                 bg=C["bg_oscuro"], fg=C["oro"]).pack()

        tk.Label(frame,
                 text="Programación Orientada a Objetos  ·  Juan Goez UNAD 213023_94",
                 font=("Arial", 9),
                 bg=C["bg_oscuro"], fg=C["gris"]).pack(pady=4)

        # --- Panel de ingreso ---
        panel = tk.Frame(frame, bg=C["bg_panel"], bd=2, relief="groove")
        panel.pack(padx=130, pady=18, fill="x")

        tk.Label(panel, text="Ingresa tu nombre, Cazador:",
                 font=("Arial", 13),
                 bg=C["bg_panel"], fg=C["texto"]).pack(pady=(22, 6))

        self.entry_nombre = tk.Entry(
            panel, font=("Arial", 15),
            bg=C["bg_card"], fg=C["oro"],
            insertbackground=C["oro"],
            justify="center", bd=0, relief="flat"
        )
        self.entry_nombre.pack(ipady=10, padx=55, fill="x")
        self.entry_nombre.insert(0, "Cazador")
        self.entry_nombre.bind("<Return>", lambda e: self._iniciar_juego())

        tk.Frame(panel, bg=C["gris"], height=1).pack(fill="x", padx=55, pady=10)

        btn = tk.Button(
            panel, text="⚔️   COMENZAR AVENTURA",
            font=("Arial", 13, "bold"),
            bg=C["oro"], fg=C["bg_oscuro"],
            activebackground="#d4900a",
            activeforeground=C["bg_oscuro"],
            bd=0, relief="flat", cursor="hand2",
            command=self._iniciar_juego
        )
        btn.pack(ipady=12, padx=55, pady=(0, 22), fill="x")

        # --- Leyenda de cofres ---
        tk.Label(frame, text="— TIPOS DE COFRES —",
                 font=("Arial", 9, "bold"),
                 bg=C["bg_oscuro"], fg=C["gris"]).pack(pady=(5, 8))

        row_cofres = tk.Frame(frame, bg=C["bg_oscuro"])
        row_cofres.pack()

        cofres_info = [
            ("📦", "Común",      "+10 pts", "#aaaaaa"),
            ("💎", "Raro",       "+25 pts", C["azul"]),
            ("👑", "Legendario", "+50 pts", C["oro"]),
            ("💀", "Maldito",    "−20 pts", C["rojo"]),
        ]

        for emoji, nombre, pts, color in cofres_info:
            card = tk.Frame(row_cofres, bg=C["bg_panel"],
                            bd=1, relief="solid")
            card.pack(side="left", padx=8, ipadx=14, ipady=8)
            tk.Label(card, text=emoji,   font=("Segoe UI Emoji", 22),
                     bg=C["bg_panel"]).pack()
            tk.Label(card, text=nombre,  font=("Arial", 9, "bold"),
                     bg=C["bg_panel"], fg=color).pack()
            tk.Label(card, text=pts,     font=("Arial", 9),
                     bg=C["bg_panel"], fg=C["texto"]).pack()

    def _iniciar_juego(self):
        """Crea la instancia de JuegoCazador y pasa a la pantalla de juego."""
        nombre = self.entry_nombre.get().strip() or "Cazador"
        self.juego = JuegoCazador(nombre)
        self._mostrar_pantalla_juego()

    # ==========================================================================
    # PANTALLA 2: Juego principal
    # ==========================================================================

    def _mostrar_pantalla_juego(self):
        """Renderiza la pantalla principal con controles e historial."""
        self._limpiar_ventana()

        # ---- Header ----
        header = tk.Frame(self.root, bg=C["bg_panel"], height=62)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(header, text=f"⚔️  {self.juego.nombre}",
                 font=("Arial", 13, "bold"),
                 bg=C["bg_panel"], fg=C["oro"]).pack(side="left", padx=20, pady=16)

        self.lbl_rondas = tk.Label(
            header, text="🎯  Rondas: 0",
            font=("Arial", 11), bg=C["bg_panel"], fg=C["texto"]
        )
        self.lbl_rondas.pack(side="right", padx=20, pady=16)

        self.lbl_puntaje = tk.Label(
            header, text="🏆  Puntaje: 0",
            font=("Arial", 13, "bold"), bg=C["bg_panel"], fg=C["verde"]
        )
        self.lbl_puntaje.pack(side="right", padx=5, pady=16)

        # Línea dorada separadora
        tk.Frame(self.root, bg=C["oro"], height=2).pack(fill="x")

        # ---- Cuerpo principal ----
        body = tk.Frame(self.root, bg=C["bg_oscuro"])
        body.pack(fill="both", expand=True, padx=14, pady=14)

        self._crear_panel_controles(body)
        self._crear_panel_historial(body)

    # ------------------------------------------------------------------
    # Panel izquierdo: controles
    # ------------------------------------------------------------------

    def _crear_panel_controles(self, parent):
        """Crea el panel izquierdo con input, botón y visualización de resultado."""
        frame = tk.Frame(parent, bg=C["bg_panel"], bd=1, relief="solid")
        frame.pack(side="left", fill="both", expand=True, padx=(0, 8))

        # Título
        tk.Label(frame, text="🔑  GENERAR CONTRASEÑA",
                 font=("Arial", 12, "bold"),
                 bg=C["bg_panel"], fg=C["oro"]).pack(pady=(18, 4))
        tk.Frame(frame, bg=C["gris"], height=1).pack(fill="x", padx=22)

        # Instrucción
        tk.Label(frame,
                 text="Ingresa la longitud de caracteres de su contraseña:",
                 font=("Arial", 10),
                 bg=C["bg_panel"], fg=C["texto"]).pack(pady=(14, 3))

        # Campo de entrada de longitud
        entry_frame = tk.Frame(frame, bg=C["bg_card"], bd=1, relief="solid")
        entry_frame.pack(padx=40)
        self.entry_longitud = tk.Entry(
            entry_frame, font=("Arial", 17, "bold"),
            bg=C["bg_card"], fg=C["oro"],
            insertbackground=C["oro"],
            justify="center", bd=0, width=8
        )
        self.entry_longitud.pack(ipady=9, padx=6)
        self.entry_longitud.insert(0, "10")
        self.entry_longitud.bind("<Return>", lambda e: self._ejecutar_ronda())

        # Botón generar
        self.btn_generar = tk.Button(
            frame, text="⚡  GENERAR CONTRASEÑA",
            font=("Arial", 12, "bold"),
            bg=C["verde"], fg=C["bg_oscuro"],
            activebackground="#00b894",
            activeforeground=C["bg_oscuro"],
            bd=0, relief="flat", cursor="hand2",
            command=self._ejecutar_ronda
        )
        self.btn_generar.pack(pady=10, padx=30, fill="x", ipady=11)

        # Display contraseña generada
        tk.Label(frame, text="Contraseña generada:",
                 font=("Arial", 9),
                 bg=C["bg_panel"], fg=C["gris"]).pack(pady=(6, 2))

        pwd_frame = tk.Frame(frame, bg=C["bg_card"], bd=1, relief="solid")
        pwd_frame.pack(padx=30, fill="x")

        self.lbl_contrasena = tk.Label(
            pwd_frame, text="— — —",
            font=("Courier New", 13, "bold"),
            bg=C["bg_card"], fg=C["oro"],
            wraplength=290, pady=9, padx=10
        )
        self.lbl_contrasena.pack(fill="x")

        # Display emoji del cofre
        self.lbl_emoji_cofre = tk.Label(
            frame, text="", font=("Segoe UI Emoji", 38),
            bg=C["bg_panel"]
        )
        self.lbl_emoji_cofre.pack(pady=(10, 2))

        # Resultado del cofre
        self.lbl_resultado = tk.Label(
            frame,
            text="Genera tu primera contraseña\npara abrir un cofre 🗝️",
            font=("Arial", 11),
            bg=C["bg_panel"], fg=C["gris"],
            wraplength=270, justify="center"
        )
        self.lbl_resultado.pack(pady=4, padx=15)

        # Puntos de esta ronda
        self.lbl_pts_ronda = tk.Label(
            frame, text="", font=("Arial", 14, "bold"),
            bg=C["bg_panel"]
        )
        self.lbl_pts_ronda.pack(pady=3)

        # Botón salir (abajo del panel)
        tk.Frame(frame, bg=C["gris"], height=1).pack(
            fill="x", padx=22, pady=10, side="bottom")

        btn_salir = tk.Button(
            frame, text="🚪  Salir al Menú Principal",
            font=("Arial", 10),
            bg=C["rojo"], fg="white",
            activebackground="#c0392b", activeforeground="white",
            bd=0, relief="flat", cursor="hand2",
            command=self._confirmar_salida
        )
        btn_salir.pack(side="bottom", pady=(0, 14),
                       padx=30, fill="x", ipady=8)

    # ------------------------------------------------------------------
    # Panel derecho: historial
    # ------------------------------------------------------------------

    def _crear_panel_historial(self, parent):
        """Crea el panel derecho con el historial de rondas jugadas."""
        frame = tk.Frame(parent, bg=C["bg_panel"], bd=1, relief="solid")
        frame.pack(side="right", fill="both", expand=True)

        tk.Label(frame, text="📜  HISTORIAL DE RONDAS",
                 font=("Arial", 12, "bold"),
                 bg=C["bg_panel"], fg=C["oro"]).pack(pady=(18, 4))
        tk.Frame(frame, bg=C["gris"], height=1).pack(fill="x", padx=22)

        # Encabezado de columnas
        col_header = tk.Frame(frame, bg=C["bg_card"])
        col_header.pack(fill="x", padx=6, pady=(6, 0))
        for texto, w in [("Ronda", 6), ("Cofre", 11), ("Pts", 6), ("Total", 7)]:
            tk.Label(col_header, text=texto,
                     font=("Arial", 8, "bold"),
                     bg=C["bg_card"], fg=C["gris"],
                     width=w, anchor="center").pack(side="left")

        # Lista con scrollbar
        list_frame = tk.Frame(frame, bg=C["bg_panel"])
        list_frame.pack(fill="both", expand=True, padx=6, pady=4)

        sb = tk.Scrollbar(list_frame, bg=C["bg_panel"])
        sb.pack(side="right", fill="y")

        self.listbox = tk.Listbox(
            list_frame,
            bg=C["bg_card"], fg=C["texto"],
            font=("Courier New", 9),
            yscrollcommand=sb.set,
            selectbackground=C["bg_oscuro"],
            activestyle="none",
            bd=0, relief="flat",
            selectforeground="white"
        )
        self.listbox.pack(side="left", fill="both", expand=True)
        sb.config(command=self.listbox.yview)

        # Estadísticas resumen
        tk.Frame(frame, bg=C["gris"], height=1).pack(fill="x", padx=22)
        self.lbl_stats = tk.Label(
            frame, text="Sin rondas aún",
            font=("Arial", 9),
            bg=C["bg_panel"], fg=C["gris"]
        )
        self.lbl_stats.pack(pady=10)

    # ==========================================================================
    # Lógica de juego (conecta la UI con JuegoCazador)
    # ==========================================================================

    def _ejecutar_ronda(self):
        """
        Obtiene la longitud ingresada, llama a juego.jugar_ronda()
        y actualiza todos los widgets de la interfaz según el resultado.
        """
        longitud_input = self.entry_longitud.get().strip()
        resultado = self.juego.jugar_ronda(longitud_input)

        cofre = resultado.get("cofre")

        # ---- Caso: error de entrada (dato no numérico o longitud inválida) ----
        #if resultado["tipo_error"] and cofre is None:
            #self.lbl_emoji_cofre.config(text="⚠️",  fg=C["rojo"])
            #self.lbl_resultado.config(
                #text=resultado["mensaje"], fg=C["rojo"])
            #self.lbl_pts_ronda.config(text="")
            #return  # No se generó contraseña ni se jugó ronda

        # ---- Actualizar contraseña mostrada ----
        if resultado["contrasena"]:
            self.lbl_contrasena.config(text=resultado["contrasena"])

        # ---- Actualizar cofre y resultado ----
        if cofre:
            self.lbl_emoji_cofre.config(text=cofre.emoji, fg=cofre.color)

            if resultado["exito"]:
                self.lbl_resultado.config(
                    text=f"✅ ¡Contraseña válida!\n{cofre.descripcion_corta()}",
                    fg=C["verde"]
                )
                pts_txt  = f"+{cofre.puntos} puntos esta ronda"
                pts_color = C["verde"]
            else:
                self.lbl_resultado.config(
                    text=f"❌ Contraseña inválida\n{cofre.descripcion_corta()}",
                    fg=C["rojo"]
                )
                pts_txt  = f"{cofre.puntos} puntos esta ronda"
                pts_color = C["rojo"]

            self.lbl_pts_ronda.config(text=pts_txt, fg=pts_color)

            # Agregar al historial (más reciente al inicio)
            signo = "+" if resultado["puntos_ronda"] > 0 else ""
            entrada = (
                f"  #{resultado['numero_ronda']:<4}"
                f"{cofre.tipo:<12}"
                f"{signo}{resultado['puntos_ronda']:<6}"
                f"{resultado['puntaje_total']}"
            )
            self.listbox.insert(0, entrada)
            self.listbox.itemconfig(
                0, fg=C["verde"] if resultado["exito"] else C["rojo"]
            )

        # ---- Actualizar header (puntaje y rondas) ----
        self.lbl_puntaje.config(text=f"🏆  Puntaje: {self.juego.puntaje}")
        self.lbl_rondas.config(text=f"🎯  Rondas: {self.juego.rondas}")

        # ---- Actualizar estadísticas del historial ----
        exitosas = sum(1 for r in self.juego.historial if r["exito"])
        fallidas = self.juego.rondas - exitosas
        self.lbl_stats.config(
            text=f"✅ Exitosas: {exitosas}  |  ❌ Fallidas: {fallidas}",
            fg=C["texto"]
        )

    def _confirmar_salida(self):
        """Pide confirmación antes de regresar al menú principal."""
        if self.juego and self.juego.rondas > 0:
            resp = messagebox.askyesno(
                "¿Regresar al Menú?",
                f"¿Deseas salir al menú principal?\n\n"
                f"🏆 Puntaje final: {self.juego.puntaje} pts\n"
                f"🎯 Rondas jugadas: {self.juego.rondas}\n\n"
                "Tu progreso no se guardará."
            )
            if resp:
                self._mostrar_pantalla_inicio()
        else:
            self._mostrar_pantalla_inicio()
