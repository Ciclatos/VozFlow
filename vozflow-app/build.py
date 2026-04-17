import PyInstaller.__main__
import os
import sys

# Ruta base
base_path = os.path.dirname(os.path.abspath(__file__))

# Argumentos para PyInstaller - SIN CONSOLA (--windowed)
args = [
    'vozflow/__main__.py',
    '--name=VozFlow',
    '--onefile',
    '--windowed',  # Esto oculta la consola
    '--noconsole', # Esto tambien asegura que no haya consola
    f'--icon={os.path.join(base_path, "assets", "icon.ico")}',
    '--add-data', f'{os.path.join(base_path, "assets")};assets',
    '--add-data', f'{os.path.join(base_path, "config.json")};.',
    '--clean',
    '--noconfirm',
    # Ocultar consola en Windows
    '--hidden-import', 'ctypes',
    '--hidden-import', 'pkg_resources',
]

print("=" * 50)
print("Construyendo VozFlow v1.0.1")
print("Sin consola - Modo GUI profesional")
print("=" * 50)
print()

PyInstaller.__main__.run(args)

print()
print("=" * 50)
print("✅ Build completado!")
print(f"Ejecutable: {os.path.join(base_path, 'dist', 'VozFlow.exe')}")
print("=" * 50)
