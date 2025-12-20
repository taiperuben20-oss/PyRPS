import customtkinter as ctk

# Configuración del tema (Modo Oscuro)
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class JuegoGUI(ctk.CTk):
    def __init__(self, callback_jugar, callback_guardar):
        super().__init__()
        self.callback_jugar = callback_jugar
        self.callback_guardar = callback_guardar # Nueva función para salir

        # --- Configuración Ventana ---
        self.title("PyRPS - Simulación Estocástica")
        self.geometry("800x600")
        self.resizable(False, False)
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # --- Encabezado ---
        self.frame_header = ctk.CTkFrame(self, height=100, corner_radius=0)
        self.frame_header.grid(row=0, column=0, sticky="ew")
        
        # Título
        ctk.CTkLabel(self.frame_header, text="PYRPS MANAGER", font=("Roboto Medium", 24)).pack(pady=10)

        # Botón de SALIR (Nuevo) - Lo ponemos flotando a la derecha
        self.btn_salir = ctk.CTkButton(
            self.frame_header,
            text="GUARDAR Y SALIR",
            fg_color="#C0392B", # Rojo profesional
            hover_color="#E74C3C",
            width=120,
            command=self.callback_guardar # Llama a la función de guardar
        )
        self.btn_salir.place(relx=0.95, rely=0.5, anchor="e")

        # Marcador
        self.lbl_marcador = ctk.CTkLabel(
            self.frame_header, 
            text="JUGADOR [ 0 ]  vs  [ 0 ] CPU", 
            font=("Roboto", 30, "bold"),
            text_color="#3B8ED0"
        )
        self.lbl_marcador.pack(pady=5)

        # --- Área de Juego ---
        self.frame_juego = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_juego.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        self.frame_juego.columnconfigure(0, weight=1)
        self.frame_juego.columnconfigure(2, weight=1)

        # Visualización Jugador
        self.caja_jugador = ctk.CTkLabel(
            self.frame_juego, text="?", width=200, height=200,
            fg_color="#2B2B2B", corner_radius=10, font=("Arial", 80)
        )
        self.caja_jugador.grid(row=1, column=0, pady=20)

        ctk.CTkLabel(self.frame_juego, text="VS", font=("Arial", 30, "bold"), text_color="gray").grid(row=1, column=1)

        # Visualización CPU
        self.caja_cpu = ctk.CTkLabel(
            self.frame_juego, text="?", width=200, height=200,
            fg_color="#2B2B2B", corner_radius=10, font=("Arial", 80)
        )
        self.caja_cpu.grid(row=1, column=2, pady=20)

        self.lbl_resultado = ctk.CTkLabel(self.frame_juego, text="Selecciona una opción para iniciar", font=("Arial", 18))
        self.lbl_resultado.grid(row=2, column=0, columnspan=3, pady=20)

        # --- Controles ---
        self.frame_controles = ctk.CTkFrame(self, height=100, corner_radius=0)
        self.frame_controles.grid(row=2, column=0, sticky="ew")
        self.frame_controles.pack_propagate(False)
        
        self.botones_container = ctk.CTkFrame(self.frame_controles, fg_color="transparent")
        self.botones_container.pack(expand=True)

        self.crear_boton("PIEDRA", "🪨")
        self.crear_boton("PAPEL", "📄")
        self.crear_boton("TIJERA", "✂️")

    def crear_boton(self, texto, icono):
        btn = ctk.CTkButton(
            self.botones_container,
            text=f"{icono} {texto}",
            width=150, height=50,
            font=("Arial", 14, "bold"),
            command=lambda: self.callback_jugar(texto) 
        )
        btn.pack(side="left", padx=10)

    def actualizar_vista(self, jugada_user, jugada_cpu, resultado, pts_user, pts_cpu):
        emojis = {"PIEDRA": "🪨", "PAPEL": "📄", "TIJERA": "✂️"}
        self.caja_jugador.configure(text=emojis[jugada_user])
        self.caja_cpu.configure(text=emojis[jugada_cpu])
        self.lbl_resultado.configure(text=resultado)
        self.lbl_marcador.configure(text=f"JUGADOR [ {pts_user} ]  vs  [ {pts_cpu} ] CPU")