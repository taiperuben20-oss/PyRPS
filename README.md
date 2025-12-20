PyRPS Manager: Sistema de Simulación Estocástica

Proyecto Integrador de Programación > Un enfoque práctico sobre algoritmos de decisión, arquitectura de software y gamificación.

Descripción del Proyecto

PyRPS Manager es una aplicación de escritorio desarrollada en Python que simula el clásico juego de "Piedra, Papel o Tijera" (Rock-Paper-Scissors).

Más allá del juego, este proyecto demuestra la implementación de conceptos avanzados de ingeniería de software:

Arquitectura MVC: Separación estricta entre Lógica, Vista y Control.

Persistencia de Datos: Guardado de historiales en archivos locales.

Programación Funcional: Uso de funciones Lambda, Map y Filter para el procesamiento de estadísticas.

Interfaz Moderna: UI desarrollada con CustomTkinter para una experiencia de usuario profesional.

Instalación y Ejecución

Prerrequisitos

Tener instalado Python 3.x.

Git (opcional, para clonar).

Pasos

Clonar el repositorio:

git clone [https://github.com/taiperuben20-oss/PyRPS.git](https://github.com/taiperuben20-oss/PyRPS.git)
cd PyRPS


Instalar dependencias:

pip install customtkinter pillow


Ejecutar la aplicación:

python main.py


Arquitectura Técnica (MVC)

El proyecto sigue el patrón de diseño Modelo-Vista-Controlador para garantizar la escalabilidad:

Componente

Archivo

Responsabilidad

Modelo

modelo/logica_juego.py

Contiene la lógica matemática, reglas de victoria, gestión de estado y persistencia de datos (I/O).

Vista

vista/interfaz_grafica.py

Gestiona la interfaz gráfica (GUI), widgets, botones y visualización de datos. No contiene lógica de negocio.

Controlador

main.py

Orquestador que conecta la Vista con el Modelo. Recibe eventos del usuario y actualiza la UI.

Características Avanzadas (Programación Funcional)

En la Unidad 4, se optimizó el módulo de reporte utilizando paradigmas funcionales:

lambda: Se utilizan funciones anónimas para formatear cadenas de texto en tiempo real.

map(): Transformación de objetos de historial a líneas de texto sin bucles iterativos explícitos.

filter(): Cálculo de estadísticas (Tasa de Victorias) filtrando resultados ganadores de manera eficiente.

Capturas / Funcionamiento

Al iniciar, selecciona una opción (Piedra, Papel, Tijera).

La CPU elegirá aleatoriamente.

El marcador se actualiza en tiempo real.

Al finalizar, presiona el botón rojo "GUARDAR Y SALIR" para generar el reporte historial_partidas.txt.


Materia: Programación Orientada a Objetos / Proyecto Integrador

Año: 2025