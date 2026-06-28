# Trabajo Práctico Integrador - Arquitectura y Sistemas Operativos (AYSO)
## Tecnicatura Universitaria en Programación - Universidad Tecnológica Nacional (UTN)
## Autor: Santiago Tomas Meza
## Año: 2026

Este repositorio contiene la entrega formal y los recursos técnicos del Trabajo Práctico Integrador correspondiente a la asignatura **Arquitectura y Sistemas Operativos**, el proyecto consiste en el análisis conceptual de la virtualización de hardware y la implementación práctica de un servidor HTTP básico desarrollado desde cero utilizando sockets TCP/IP nativos en **Python 3**, desplegado de manera aislada sobre un entorno **Ubuntu Server 26.04**.

---

## Estructura de la Carpeta Digital

El repositorio se encuentra organizado siguiendo una simulación real del entorno de desarrollo para auditar de forma prolija los recursos utilizados:

***`compartido/`**: Directorio raíz que emula la carpeta física de intercambio sincronizada con el hipervisor.
  ***`servidor.py`**: Código fuente estructurado en Python 3 para la gestión del socket de red, procesamiento de peticiones y despacho del documento HTML.
***`TPI-AYSO-SantiagoMeza-Virtualizacion.pdf`**: Informe de desarrollo formal del caso práctico en formato PDF (incluye Introducción, Marco Teórico, Desarrollo, Metodología, Resultados y Conclusiones).
***`README.md`**: Guía de documentación de la infraestructura y directivas de despliegue (este archivo).

---

## Especificaciones Técnicas del Servidor

El script `servidor.py` implementa un flujo básico de arquitectura cliente-servidor a nivel de capa de aplicación, interactuando directamente con la pila TCP/IP del kernel mediante sockets de bajo nivel:

* **Protocolo de Aplicación:** HTTP/1.1 de texto plano.
* **Capa de Transporte:** TCP (Orientado a la conexión mediante primitivas `socket.SOCK_STREAM`).
* **Dirección de Escucha (Binding):** `0.0.0.0` (Habilita la escucha pasiva en todas las interfaces de red físicas y virtuales disponibles en la VM).
* **Puerto de Escucha:** 80 (Puerto HTTP estándar de servicios bien conocidos, requiriendo privilegios de superusuario `sudo` para su enlace).
* **Intérprete Utilizado:** Python 3.x (Sintaxis adaptada para compatibilidad estricta mediante funciones de impresión normalizadas).

---

## Guía de Despliegue en la Máquina Virtual

Para reproducir el entorno y ejecutar de forma segura el servicio web en Ubuntu Server desde el hipervisor Oracle VirtualBox, siga la siguiente secuencia de comandos CLI:

### 1. Preparación de la Red en el Hipervisor
Antes de inicializar el sistema invitado (*Guest*), modifique los ajustes de hardware de VirtualBox y configure el adaptador de red en **Modo Puente (Bridged)** asociado a la tarjeta de red física de la estación de trabajo anfitriona (*Host*). Esto permitirá que el enrutador local asigne una dirección IPv4 privada en el mismo rango de la red LAN (por ejemplo, `192.168.0.109`).

### 2. Sincronización mediante Carpeta Compartida
Para mitigar el error humano, la transcripción manual o fallas de conectividad externa, monte el directorio compartido del hipervisor en el punto de montaje lógico de Linux:
```bash
sudo mount -t vboxsf compartido /mnt/shared

### 3. Aislamiento y Persistencia del Script
Copie el código limpio desde el almacenamiento compartido hacia el directorio local del usuario (Home) para aislar los procesos de ejecución:
cp /mnt/shared/servidor.py ~/

### 4. Lanzamiento del Socket HTTP
Inicie el intérprete bajo las directivas del administrador del sistema para permitir el amarre al puerto restringido 80:
sudo python3 ~/servidor.py
Una vez inicializado, la consola bloqueará el hilo de ejecución mostrando la directiva pasiva: [*] Servidor HTTP activo y escuchando en el puerto 80...

### 5. Auditoría Externa (Validación del Servicio)
Desde el navegador web del sistema anfitrión (Windows), realice una petición GET ingresando el direccionamiento IPv4 previamente verificado mediante ip a:
[http://192.168.0.109](http://192.168.0.109)
El servidor de sockets resolverá la petición de manera fluida, devolviendo una cabecera de respuesta con el código de estado HTTP/1.1 200 OK y renderizando el documento HTML institucional diseñado.

---
Video Explicativo y Defensa del Proyecto

Enlace: https://drive.google.com/file/d/12XCbQscDW5UL6ZEpNuShlfndTq7RpZLC/view?usp=drive_link

