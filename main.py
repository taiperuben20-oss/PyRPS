import sys
import os

# Ajuste técnico para asegurar que Python encuentre las carpetas 'vista' y 'modelo'
# Esto ayuda a evitar errores de importación si ejecutas desde una terminal diferente
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from vista.interfaz_grafica import JuegoGUI
from modelo.logica_juego import JuegoLogica

# --- CLASE CONTROLADOR (El Cerebro) ---
class ControladorJuego:
    def __init__(self):
        # 1. Iniciamos la lógica (Reglas matemáticas)
        self.logica = JuegoLogica()
        
        # 2. Iniciamos la vista (Ventana)
        #    Le pasamos 'self.jugar_turno' como "callback".
        #    Esto significa: "Vista, cuando el usuario toque un botón, llama a esta función mía".
        self.vista = JuegoGUI(self.jugar_turno)

    def jugar_turno(self, opcion_usuario):
        """
        Este método se ejecuta CADA VEZ que el usuario hace clic en un botón (Piedra/Papel/Tijera).
        Recibe la elección del usuario desde la Vista.
        """
        print(f"--> Usuario eligió: {opcion_usuario}")
        
        # A. Pedimos a la lógica que la CPU elija una opción al azar
        opcion_cpu = self.logica.generar_opcion_cpu()
        
        # B. Pedimos a la lógica que determine quién ganó y nos dé el mensaje
        codigo_ganador, mensaje = self.logica.determinar_ganador(opcion_usuario, opcion_cpu)
        
        # C. Pedimos los puntajes actualizados para mostrarlos
        pts_user, pts_cpu = self.logica.obtener_marcadores()
        
        # D. Mandamos toda esta información de vuelta a la Vista para que actualice la pantalla
        self.vista.actualizar_vista(
            opcion_usuario, 
            opcion_cpu, 
            mensaje, 
            pts_user, 
            pts_cpu
        )

    def iniciar(self):
        # Arranca el bucle principal de la ventana
        self.vista.mainloop()

# --- BLOQUE PRINCIPAL DE EJECUCIÓN ---
if __name__ == "__main__":
    print("Iniciando Sistema PyRPS...")
    # Creamos la instancia del controlador
    app = ControladorJuego()
    # Iniciamos la aplicación
    app.iniciar()