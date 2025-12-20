import random

class JuegoLogica:
    def __init__(self):
        # Inicializamos los puntajes en 0
        self.puntaje_usuario = 0
        self.puntaje_cpu = 0
        
        # Diccionario para convertir números a texto/emojis
        self.opciones = {
            "PIEDRA": "🪨",
            "PAPEL": "📄",
            "TIJERA": "✂️"
        }

    def generar_opcion_cpu(self):
        """La CPU elige una opción al azar"""
        return random.choice(["PIEDRA", "PAPEL", "TIJERA"])

    def determinar_ganador(self, usuario, cpu):
        """
        Compara las opciones y retorna:
        0 = Empate
        1 = Gana Usuario
        2 = Gana CPU
        """
        if usuario == cpu:
            return 0, "¡EMPATE!"
        
        # Reglas de victoria del usuario
        victoria_usuario = (
            (usuario == "PIEDRA" and cpu == "TIJERA") or
            (usuario == "PAPEL" and cpu == "PIEDRA") or
            (usuario == "TIJERA" and cpu == "PAPEL")
        )

        if victoria_usuario:
            self.puntaje_usuario += 1
            return 1, "¡GANASTE LA RONDA!"
        else:
            self.puntaje_cpu += 1
            return 2, "CPU GANA LA RONDA"

    def obtener_marcadores(self):
        return self.puntaje_usuario, self.puntaje_cpu