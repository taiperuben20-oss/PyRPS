import random
import json
from datetime import datetime

class JuegoLogica:
    """
    Clase encargada de la lógica de negocio del sistema PyRPS.
    Maneja el estado, las reglas de victoria y la persistencia de datos.
    """
    
    def __init__(self):
        # Estructuras de datos (Requisito Unidad 3)
        self.puntaje_usuario = 0
        self.puntaje_cpu = 0
        self.opciones = ["PIEDRA", "PAPEL", "TIJERA"]
        
        # LISTA para almacenar el historial de la sesión (Requisito: Arrays/Listas)
        self.historial = []

    def generar_opcion_cpu(self):
        """
        Selecciona pseudoaleatoriamente una opción para la CPU.
        Retorna: str (PIEDRA, PAPEL o TIJERA)
        """
        return random.choice(self.opciones)

    def determinar_ganador(self, usuario, cpu):
        """
        Algoritmo principal de decisión.
        Compara las entradas y determina el ganador según reglas clásicas.
        """
        resultado_txt = ""
        
        # 1. Verificación de Empate
        if usuario == cpu:
            resultado_txt = "¡EMPATE!"
            codigo = 0
        
        else:
            # 2. Lógica de victoria (Estructura condicional compuesta)
            victoria_usuario = (
                (usuario == "PIEDRA" and cpu == "TIJERA") or
                (usuario == "PAPEL" and cpu == "PIEDRA") or
                (usuario == "TIJERA" and cpu == "PAPEL")
            )

            if victoria_usuario:
                self.puntaje_usuario += 1
                resultado_txt = "¡GANASTE LA RONDA!"
                codigo = 1
            else:
                self.puntaje_cpu += 1
                resultado_txt = "LA CPU GANA LA RONDA"
                codigo = 2

        # 3. Guardado en memoria (Uso de Listas y Diccionarios)
        registro = {
            "hora": datetime.now().strftime("%H:%M:%S"),
            "usuario": usuario,
            "cpu": cpu,
            "resultado": resultado_txt
        }
        self.historial.append(registro)
        
        return codigo, resultado_txt

    def obtener_marcadores(self):
        """Retorna una tupla con los puntajes actuales."""
        return self.puntaje_usuario, self.puntaje_cpu

    def guardar_historial_en_archivo(self):
        """
        Persistencia de datos: Escribe el historial en un archivo de texto.
        (Requisito: Manejo de archivos/Persistencia)
        """
        try:
            with open("historial_partidas.txt", "w", encoding="utf-8") as archivo:
                archivo.write("=== REPORTE DE PARTIDAS PYRPS ===\n")
                archivo.write(f"Fecha: {datetime.now().strftime('%Y-%m-%d')}\n\n")
                
                # Estructura repetitiva (Bucle FOR) - Requisito Unidad 3
                for i, partida in enumerate(self.historial, 1):
                    linea = f"{i}. [Hora: {partida['hora']}] Tú: {partida['usuario']} vs CPU: {partida['cpu']} -> {partida['resultado']}\n"
                    archivo.write(linea)
                    
                archivo.write(f"\nMARCADOR FINAL: Jugador {self.puntaje_usuario} - {self.puntaje_cpu} CPU\n")
            return True
        except Exception as e:
            print(f"Error al guardar historial: {e}")
            return False