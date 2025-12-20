import random
import json
from datetime import datetime

class JuegoLogica:
    """
    Clase encargada de la lógica de negocio del sistema PyRPS.
    ACTUALIZACIÓN SEMANA 7: Optimización con Programación Funcional.
    """
    
    def __init__(self):
        self.puntaje_usuario = 0
        self.puntaje_cpu = 0
        self.opciones = ["PIEDRA", "PAPEL", "TIJERA"]
        self.historial = []

    def generar_opcion_cpu(self):
        return random.choice(self.opciones)

    def determinar_ganador(self, usuario, cpu):
        resultado_txt = ""
        codigo = 0
        
        if usuario == cpu:
            resultado_txt = "¡EMPATE!"
            codigo = 0
        else:
            # Reglas de victoria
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

        # Guardamos datos crudos (diccionario)
        self.historial.append({
            "hora": datetime.now().strftime("%H:%M:%S"),
            "usuario": usuario,
            "cpu": cpu,
            "resultado": resultado_txt,
            "ganador_codigo": codigo # 1=User, 2=CPU, 0=Empate
        })
        
        return codigo, resultado_txt

    def obtener_marcadores(self):
        return self.puntaje_usuario, self.puntaje_cpu

    # --- OPTIMIZACIÓN FUNCIONAL (REQUISITO SEMANA 7) ---
    def guardar_historial_en_archivo(self):
        """
        Guarda el historial aplicando conceptos de Programación Funcional:
        1. Lambda Functions: Para formatear texto en una línea.
        2. Map: Para transformar la lista de objetos en lista de textos sin bucles for.
        3. Filter: Para calcular estadísticas rápidas.
        """
        try:
            with open("historial_partidas.txt", "w", encoding="utf-8") as archivo:
                archivo.write("=== REPORTE FINAL PYRPS (MODO FUNCIONAL) ===\n")
                archivo.write(f"Fecha: {datetime.now().strftime('%Y-%m-%d')}\n\n")
                
                # --- 1. USO DE LAMBDA Y MAP ---
                # En lugar de un bucle 'for', usamos un mapa para transformar datos
                formatear = lambda x: f"{x[0]}. [{x[1]['hora']}] Tú: {x[1]['usuario']} vs CPU: {x[1]['cpu']} -> {x[1]['resultado']}\n"
                
                # 'map' aplica la función a cada elemento de la lista
                lineas_formateadas = list(map(formatear, enumerate(self.historial, 1)))
                
                # Escribimos todo de una sola vez (más eficiente)
                archivo.writelines(lineas_formateadas)
                
                # --- 2. USO DE FILTER PARA ESTADÍSTICAS ---
                # Filtramos las partidas donde ganó el usuario (código 1) sin usar 'if'
                victorias = list(filter(lambda x: x['ganador_codigo'] == 1, self.historial))
                total = len(self.historial)
                tasa_exito = (len(victorias) / total * 100) if total > 0 else 0
                
                archivo.write(f"\n--- ESTADÍSTICAS AVANZADAS ---\n")
                archivo.write(f"Partidas jugadas: {total}\n")
                archivo.write(f"Tasa de victorias del usuario: {tasa_exito:.1f}%\n")
                archivo.write(f"Racha final: Jugador {self.puntaje_usuario} - {self.puntaje_cpu} CPU\n")
                
            return True
        except Exception as e:
            print(f"Error funcional: {e}")
            return False