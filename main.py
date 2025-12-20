import sys
import os

# Ajuste técnico para asegurar que Python encuentre las carpetas 'vista' y 'modelo'
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from vista.interfaz_grafica import JuegoGUI
from modelo.logica_juego import JuegoLogica

# --- CLASE CONTROLADOR (El Cerebro) ---
class ControladorJuego:
    def __init__(self):
        # 1. Iniciamos la lógica (Reglas matemáticas y gestión de datos)
        self.logica = JuegoLogica()
        
        # 2. Iniciamos la vista (Ventana)
        #    AHORA PASAMOS DOS FUNCIONES A LA VISTA:
        #    a) self.jugar_turno: Para cuando hacen clic en Piedra/Papel/Tijera
        #    b) self.guardar_y_salir: Para cuando hacen clic en el botón rojo
        self.vista = JuegoGUI(
            self.jugar_turno, 
            self.guardar_y_salir
        )

    def jugar_turno(self, opcion_usuario):
        """
        Lógica principal del turno. Se ejecuta al jugar.
        """
        print(f"--> Usuario eligió: {opcion_usuario}")
        
        # A. La CPU elige
        opcion_cpu = self.logica.generar_opcion_cpu()
        
        # B. Determinamos ganador
        codigo, mensaje = self.logica.determinar_ganador(opcion_usuario, opcion_cpu)
        
        # C. Obtenemos puntajes
        pts_user, pts_cpu = self.logica.obtener_marcadores()
        
        # D. Actualizamos la pantalla
        self.vista.actualizar_vista(
            opcion_usuario, 
            opcion_cpu, 
            mensaje, 
            pts_user, 
            pts_cpu
        )

    def guardar_y_salir(self):
        """
        Esta función se activa EXCLUSIVAMENTE con el botón rojo.
        Guarda el historial en un archivo y cierra la aplicación.
        """
        print("Botón presionado: Guardando historial de partidas...")
        
        # Llamamos al modelo para que escriba el archivo
        exito = self.logica.guardar_historial_en_archivo()
        
        if exito:
            print("¡Archivo 'historial_partidas.txt' generado correctamente!")
        else:
            print("Hubo un error al guardar el archivo.")
            
        print("Cerrando aplicación...")
        self.vista.destroy() # Cierra la ventana visual
        sys.exit() # Termina el proceso de Python por completo

    def iniciar(self):
        # Arranca el bucle principal de la ventana
        self.vista.mainloop()

# --- BLOQUE PRINCIPAL DE EJECUCIÓN ---
if __name__ == "__main__":
    print("Iniciando Sistema PyRPS...")
    app = ControladorJuego()
    app.iniciar()