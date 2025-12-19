import os

# Definimos la estructura profesional del proyecto (MVC)
structure = {
    "PyRPS_System": [
        "README.md",
        "requirements.txt",
        ".gitignore",
        "main.py",  # El punto de entrada (Controlador Principal)
        {
            "modelo": [
                "__init__.py",
                "logica_juego.py",  # Aquí irán las reglas
                "persistencia.py"   # Para guardar el historial
            ]
        },
        {
            "vista": [
                "__init__.py",
                "interfaz_grafica.py", # Aquí irá CustomTkinter
                "assets" # Carpeta para imágenes/íconos
            ]
        },
        {
            "controlador": [
                "__init__.py",
                "gestor_eventos.py" # Conecta vista y modelo
            ]
        }
    ]
}

# Contenido inicial para el README.md (Para impresionar al profe)
readme_content = """# PyRPS: Sistema de Simulación de Decisiones Probabilísticas

### Descripción
Este proyecto es una implementación profesional del algoritmo de decisión 'Piedra, Papel o Tijera' utilizando Python y patrones de arquitectura de software.

### Arquitectura
El sistema sigue el patrón **MVC (Modelo-Vista-Controlador)**:
- **Modelo:** Lógica de negocio y probabilidad.
- **Vista:** Interfaz gráfica moderna con CustomTkinter.
- **Controlador:** Gestión de eventos y flujo de datos.

### Instalación
1. Clonar el repositorio.
2. Ejecutar `pip install -r requirements.txt`.
3. Correr `python main.py`.

### Autores
- [Tu Nombre Aquí]
"""

# Contenido para .gitignore (Para que no se suba basura a GitHub)
gitignore_content = """
__pycache__/
*.pyc
.env
.vscode/
"""

def create_structure(base_path, structure_list):
    for item in structure_list:
        if isinstance(item, str):
            # Es un archivo
            file_path = os.path.join(base_path, item)
            with open(file_path, 'w', encoding='utf-8') as f:
                if item == "README.md":
                    f.write(readme_content)
                elif item == ".gitignore":
                    f.write(gitignore_content)
                elif item == "requirements.txt":
                    f.write("customtkinter\npillow") # Librerías necesarias
                elif item.endswith(".py"):
                    f.write(f"# Módulo: {item}\n# Descripción: Componente del sistema PyRPS\n")
            print(f"Creado archivo: {file_path}")
        elif isinstance(item, dict):
            # Es una carpeta
            for folder_name, contents in item.items():
                folder_path = os.path.join(base_path, folder_name)
                os.makedirs(folder_path, exist_ok=True)
                print(f"Creada carpeta: {folder_path}")
                create_structure(folder_path, contents)

# Ejecutar la creación
if __name__ == "__main__":
    current_dir = os.getcwd()
    print("Generando estructura del proyecto...")
    create_structure(current_dir, structure["PyRPS_System"])
    print("\n¡Estructura lista! Ahora abre esta carpeta en VS Code.")