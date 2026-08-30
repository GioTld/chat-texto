# chat-texto

Chat de texto punto a punto sobre sockets TCP. Un proceso actúa como servidor y
abre un puerto; otro proceso actúa como cliente y se conecta a ese puerto. Una
vez establecida la conexión, ambos lados escriben y leen mensajes al mismo tiempo.

Proyecto de la asignatura Taller de Redes (Ingeniería Informática).

## Requisitos de instalación

- Python 3.8 o superior. No hay dependencias externas.
- Solo se usan módulos de la biblioteca estándar: `socket` y `threading`.
- No se necesita `pip install` ni entorno virtual.

Para comprobar la versión de Python:

```bash
python3 --version
```

## Lenguaje y versión utilizada

- Lenguaje: Python 3.
- Probado con Python 3.10 en Linux. El código es portable a Windows y macOS.

## Bibliotecas necesarias

Ninguna fuera de la biblioteca estándar:

- `socket`: creación de sockets y comunicación de red.
- `threading`: hilo dedicado a recibir mensajes mientras el hilo principal envía.

## Dirección IP y puerto utilizados

La configuración está en constantes al inicio de cada archivo.

| Archivo       | Constante         | Valor por defecto | Significado                                             |
|---------------|-------------------|-------------------|--------------------------------------------------------|
| `servidor.py` | `DIRECCION`       | `0.0.0.0`         | Acepta conexiones por cualquier interfaz de red.       |
| `servidor.py` | `PUERTO`          | `9000`            | Puerto en el que el servidor escucha.                  |
| `servidor.py` | `LONGITUD_MAXIMA` | `1000`            | Límite máximo de caracteres por mensaje.               |
| `cliente.py`  | `SERVIDOR`        | `127.0.0.1`       | Dirección del servidor al que se conecta el cliente.   |
| `cliente.py`  | `PUERTO`          | `9000`            | Debe coincidir con el puerto del servidor.             |
| `cliente.py`  | `LONGITUD_MAXIMA` | `1000`            | Límite máximo de caracteres por mensaje.               |

Para conectarse desde otro equipo, edita `SERVIDOR` en `cliente.py` y pon la IP
de la máquina donde corre el servidor (por ejemplo `192.168.1.20`). El puerto
debe ser el mismo en los dos lados.

## Comandos para iniciar el servidor

En una terminal, dentro de la carpeta del proyecto:

```bash
python3 servidor.py
```

Salida esperada:

```
Esperando conexión en el puerto 9000...
```

## Comandos para iniciar el cliente

En otra terminal (mismo equipo o equipo distinto de la misma red):

```bash
python3 cliente.py
```

Salida esperada:

```
Conectado al servidor 127.0.0.1:9000
```

## Ejemplo básico de ejecución

1. Terminal 1:

   ```bash
   $ python3 servidor.py
   Esperando conexión en el puerto 9000...
   Cliente conectado desde 127.0.0.1:52344
   ```

2. Terminal 2:

   ```bash
   $ python3 cliente.py
   Conectado al servidor 127.0.0.1:9000
   ```

3. Escribe en la terminal del cliente y pulsa Enter:

   ```
   hola servidor
   ```

   En la terminal del servidor aparece:

   ```
   Cliente: hola servidor
   ```

4. Escribe en la terminal del servidor:

   ```
   hola cliente
   ```

   En la terminal del cliente aparece:

   ```
   Servidor: hola cliente
   ```

5. Para terminar, cierra cualquiera de los dos con `Ctrl+C`. El otro extremo
   detecta el cierre, muestra `La conexión fue cerrada por el otro extremo.` y
   libera sus sockets.

## Estructura de archivos

```
chat-texto/
├── servidor.py   Servidor TCP: bind, listen, accept y bucle de chat.
├── cliente.py    Cliente TCP: connect y bucle de chat.
└── README.md     Este archivo.
```

## Validaciones y manejo de errores

Validaciones antes de enviar:

- Se descartan las líneas vacías o compuestas solo por espacios.
- Se rechazan los mensajes que superan la longitud máxima (`LONGITUD_MAXIMA`), con un
  aviso en pantalla.

Validación al recibir:

- El texto recibido se decodifica como UTF-8 dentro de un bloque `try`. Si la
  codificación no es válida, el mensaje se descarta con un aviso en lugar de
  cortar la conexión.

Errores que se manejan de forma controlada:

- Servidor no disponible (`ConnectionRefusedError` en el cliente): mensaje claro
  y salida sin traza de error.
- Puerto ocupado al iniciar el servidor (`OSError` en `bind`): se informa y el
  programa termina.
- Caída de la conexión durante la conversación (`OSError` en `recv` o `sendall`):
  el bucle afectado termina de forma ordenada.
- Cierre del otro extremo: `recv` devuelve una cadena vacía, se informa y se sale
  del bucle de recepción.
- `Ctrl+C` (`KeyboardInterrupt`): se captura para cerrar los sockets antes de
  salir.

## Cierre y liberación de recursos

Cada programa cierra su socket en un bloque `finally`, así que la liberación
ocurre tanto en un cierre normal como ante un error o una interrupción. El
cliente cierra el socket de la conexión. El servidor cierra primero el socket de
la conexión y luego el de escucha. Los hilos de recepción son `daemon`, por lo
que no impiden que el proceso termine.

## Limitaciones conocidas

- Admite un cliente a la vez.
- No hay framing de mensajes: se asume texto corto de una línea. Dos mensajes
  enviados muy seguidos podrían leerse juntos en un mismo `recv`.
- El tráfico viaja en texto plano, sin cifrado.
