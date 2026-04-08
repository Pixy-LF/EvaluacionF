# CryptoTool - Paquete de Cifrado AES-256 (EAX)

**Estudiante:** Lucas Fariña  
**Asignatura:** Blockchain

## 1. Descripción del Proyecto
El programa es una herramienta de linea de comandos que fue desarrollada en python para el cifrado y descifrado de archivos de texto plano. Utilice la libreria "pycryptodome" para agregar los estandares de seguridad.

## 2. Especificaciones Técnicas
**Algoritmo:** AES (Advanced Encryption Standard).
**Tamaño de llave:** **256 bits (32 bytes)**.
Elegi este tamaño basicamente por ser el estandar mas apto contra ataques de fuerza bruta 
**Modo de operación:** **EAX (Authenticated Encryption)**.
    * Seleccione el modo "EAX" porque es capaz de proporcionar tanto como confidencialidad como integridad simultaneamente. A diferencia de los modos como CBC, EAX detecta si el archivo fue manipulado antes de descifrarñp, esto gracias al tag de autenticidad, asi eliminando la necesidad de gestionar el padding manualmente y aumentando la seguridad.

## 3. Instrucciones de Uso

## Instalación de dependencias:
```bash
pip install pycryptodome
