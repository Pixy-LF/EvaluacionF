import os
import argparse
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# Nombre del archivo donde se guardará la llave
KEY_FILE = "secret.key"

def generar_llave():
    """Genera una llave aleatoria de 256 bits."""
    llave = get_random_bytes(32)
    with open(KEY_FILE, "wb") as f:
        f.write(llave)
    print(f"[*] Llave creada y guardada en: {KEY_FILE}")

def cargar_llave():
    """Lee la llave del archivo."""
    if not os.path.exists(KEY_FILE):
        raise Exception("Error: No se encuentra 'secret.key'. Primero genera la llave.")
    with open(KEY_FILE, "rb") as f:
        return f.read()

def cifrar(nombre_archivo):
    """Cifra un archivo usando AES en modo EAX."""
    # Validación de tamaño para la tarea (máximo 1KB)
    if os.path.getsize(nombre_archivo) > 1024:
        print("[!] El archivo es demasiado grande (máximo 1KB).")
        return

    llave = cargar_llave()
    # EAX es un modo que cifra y además verifica que nadie cambie los datos
    cifrador = AES.new(llave, AES.MODE_EAX)
    
    with open(nombre_archivo, "rb") as f:
        datos_originales = f.read()

    texto_cifrado, tag = cifrador.encrypt_and_digest(datos_originales)

    # El archivo resultante (.enc) guarda el Nonce, el Tag y el contenido cifrado
    with open(nombre_archivo + ".enc", "wb") as f:
        for x in (cifrador.nonce, tag, texto_cifrado):
            f.write(x)
    print(f"[+] Archivo cifrado con éxito: {nombre_archivo}.enc")

def descifrar(nombre_archivo):
    """Descifra el archivo y recupera el texto original."""
    llave = cargar_llave()
    
    with open(nombre_archivo, "rb") as f:
        nonce = f.read(16)
        tag = f.read(16)
        texto_cifrado = f.read()

    cifrador = AES.new(llave, AES.MODE_EAX, nonce=nonce)
    
    try:
        # Aquí se descifra y se verifica la integridad al mismo tiempo
        datos_originales = cifrador.decrypt_and_verify(texto_cifrado, tag)
        nombre_salida = nombre_archivo.replace(".enc", ".dec")
        with open(nombre_salida, "wb") as f:
            f.write(datos_originales)
        print(f"[+] Descifrado exitoso. Archivo recuperado: {nombre_salida}")
    except ValueError:
        print("[!] ERROR: Llave incorrecta o el archivo fue alterado.")

if __name__ == "__main__":
    # Configuración de los comandos para usar en la terminal (CLI)
    parser = argparse.ArgumentParser(description="Herramienta Criptográfica de pixy")
    parser.add_argument("accion", choices=["gen-key", "encrypt", "decrypt"], help="Acción a realizar")
    parser.add_argument("archivo", nargs="?", help="Nombre del archivo a procesar")

    args = parser.parse_args()

    if args.accion == "gen-key":
        generar_llave()
    elif args.accion == "encrypt" and args.archivo:
        cifrar(args.archivo)
    elif args.accion == "decrypt" and args.archivo:
        descifrar(args.archivo)
    else:
        print("Uso: python crypto_tool.py [gen-key | encrypt | decrypt] [nombre_archivo]")