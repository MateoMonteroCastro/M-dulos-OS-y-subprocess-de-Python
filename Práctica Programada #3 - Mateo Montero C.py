# Práctica Programada #3 - Mateo Montero

import os
import subprocess

def obtener_info_sistema():
    nombre_so = os.name
    print(f"\n🖥️ Sistema operativo detectado: {nombre_so}")

    dir_trabajo = os.getcwd()
    print(f"📂 Directorio actual: {dir_trabajo}")

    ruta_objetivo = "." 
    contenido = os.listdir(ruta_objetivo)
    print(f"\n📁 Contenido de '{ruta_objetivo}':")
    for item in contenido:
        print(f"- {item}")

    verificar = "archivo_o_directorio.txt"
    existe = os.path.exists(verificar)
    print(f"\n🔍 Existencia de '{verificar}': {'Sí existe' if existe else 'No existe'}")

def ejecutar_comando_red():
    comando = "ipconfig" if os.name == "nt" else "ip a"
    resultado = subprocess.run(comando, shell=True, capture_output=True, text=True)
    salida = resultado.stdout

    print("\n🌐 Información de la red:")
    print(salida)

    lineas_utiles = [linea.strip() for linea in salida.splitlines() if "inet " in linea or "IPv4" in linea]
    print("\n📡 IPs detectadas:")
    for linea in lineas_utiles:
        print(f"- {linea}")

def hacer_ping():
    comando = "ping -n 4 www.google.com" if os.name == "nt" else "ping -c 4 www.google.com"
    proceso = subprocess.Popen(comando, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    print("\n📶 Enviando ping a www.google.com...\n")
    while True:
        salida = proceso.stdout.readline()
        if not salida:
            break
        print(salida.strip())

    proceso.stdout.close()
    proceso.wait()

if __name__ == "__main__":
    print("=== INFORME DEL SISTEMA ===")
    obtener_info_sistema()
    ejecutar_comando_red()
    hacer_ping()
