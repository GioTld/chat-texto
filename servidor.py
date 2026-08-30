import socket
import threading


DIRECCION = "0.0.0.0"
PUERTO = 9000


def recibir_mensajes(conexion: socket.socket, nombre: str) -> None:
    while True:
        try:
            datos = conexion.recv(1024)
            if not datos:
                break
            print(f"{nombre}: {datos.decode()}")
        except OSError:
            break


def enviar_mensajes(conexion: socket.socket) -> None:
    while True:
        mensaje = input()
        if not mensaje:
            continue
        try:
            conexion.sendall(mensaje.encode())
        except OSError:
            break


def main() -> None:
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((DIRECCION, PUERTO))
    servidor.listen(1)

    print(f"Esperando conexión en el puerto {PUERTO}...")

    conexion, direccion = servidor.accept()
    print(f"Cliente conectado desde {direccion[0]}:{direccion[1]}")

    hilo_recepcion = threading.Thread(
        target=recibir_mensajes,
        args=(conexion, "Cliente"),
        daemon=True,
    )
    hilo_recepcion.start()

    enviar_mensajes(conexion)

    conexion.close()
    servidor.close()


if __name__ == "__main__":
    main()
