import socket

HOST = '0.0.0.0'
PORT = 80

def iniciar_servidor():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((HOST, PORT))
        servidor.listen()
        print(f"[*] Servidor HTTP activo y escuchando en el puerto {PORT}...")

        while True:
            conexion, direccion = servidor.accept()
            with conexion:
                print(f"\n[+] Conexión establecida desde: {direccion}")
                peticion = conexion.recv(1024).decode('utf-8')
                print(peticion)
                
                cuerpo_html = """<!DOCTYPE html>
<html>
<head><title>Trabajo Integrador AYSO</title><meta charset="utf-8"></head>
<body style="font-family: Arial; text-align: center; background-color: #f0f2f5; padding-top: 50px;">
    <div style="background-color: white; display: inline-block; padding: 30px; border-radius: 10px; box-shadow: 0px 4px 10px rgba(0,0,0,0.1);">
        <h1 style="color: #1877f2;">¡Conexión Exitosa!</h1>
        <h2>Arquitectura y Sistemas Operativos</h2>
        <p>Servidor HTTP ejecutándose en Ubuntu Server mediante Python.</p>
        <hr style="border: 0; border-top: 1px solid #ccc;">
        <footer style="color: #777;">UTN</footer>
    </div>
</body>
</html>"""

                respuesta_http = (
                    "HTTP/1.1 200 OK\r\n"
                    "Content-Type: text/html; charset=utf-8\r\n"
                    f"Content-Length: {len(cuerpo_html.encode('utf-8'))}\r\n"
                    "Connection: close\r\n"
                    "\r\n" + cuerpo_html
                )
                conexion.sendall(respuesta_http.encode('utf-8'))

if __name__ == '__main__':
    iniciar_servidor()