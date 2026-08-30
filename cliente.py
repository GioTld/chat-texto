import socket
import threading


SERVIDOR = "127.0.0.1"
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
    conexion = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    conexion.connect((SERVIDOR, PUERTO))

    print(f"Conectado al servidor {SERVIDOR}:{PUERTO}")

    hilo_recepcion = threading.Thread(
        target=recibir_mensajes,
        args=(conexion, "Servidor"),
        daemon=True,
    )
    hilo_recepcion.start()

    enviar_mensajes(conexion)

    conexion.close()


if __name__ == "__main__":
    main()
