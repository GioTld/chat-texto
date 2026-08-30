import socket
import threading

DIRECCION = "0.0.0.0"
PUERTO = 9000
LONGITUD_MAXIMA = 1000


def recibir_mensajes(conexion: socket.socket, nombre: str) -> None:
    while True:
        try:
            datos = conexion.recv(1024)
            if not datos:
                print("\nLa conexión fue cerrada por el otro extremo.")
                break
            try:
                mensaje = datos.decode("utf-8")
                print(f"{nombre}: {mensaje}")
            except UnicodeDecodeError:
                print("Mensaje recibido descartado: codificación UTF-8 no válida.")
        except OSError:
            break


def enviar_mensajes(conexion: socket.socket) -> None:
    while True:
        try:
            mensaje = input().strip()
            if not mensaje:
                continue
            if len(mensaje) > LONGITUD_MAXIMA:
                print(f"Error: el mensaje supera el límite de {LONGITUD_MAXIMA} caracteres.")
                continue
            conexion.sendall(mensaje.encode("utf-8"))
        except (OSError, EOFError):
            break


def main() -> None:
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    conexion = None

    try:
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

    except OSError as error:
        print(f"Error en el servidor: {error}")
    except KeyboardInterrupt:
        print("\nServidor finalizado por el usuario.")
    finally:
        if conexion:
            conexion.close()
        servidor.close()


if __name__ == "__main__":
    main()
