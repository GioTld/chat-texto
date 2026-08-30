# chat-texto

Chat de texto punto a punto sobre sockets TCP. Un proceso actúa como servidor y abre un puerto; otro proceso actúa como cliente y se conecta a ese puerto. Una vez establecida la conexión, ambos lados escriben y leen mensajes al mismo tiempo.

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

| Archivo       | Constante   | Valor por defecto | Significado                                             |
|---------------|-------------|-------------------|--------------------------------------------------------|
| `servidor.py` | `DIRECCION` | `0.0.0.0`         | Acepta conexiones por cualquier interfaz de red.       |
| `servidor.py` | `PUERTO`    | `9000`            | Puerto en el que el servidor escucha.                  |
| `cliente.py`  | `SERVIDOR`  | `127.0.0.1`       | Dirección del servidor al que se conecta el cliente.   |
| `cliente.py`  | `PUERTO`    | `9000`            | Debe coincidir con el puerto del servidor.             |

Para conectarse desde otro equipo, edita `SERVIDOR` en `cliente.py` y pon la IP de la máquina donde corre el servidor (por ejemplo `192.168.1.20`). El puerto debe ser el mismo en los dos lados.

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

5. Para terminar, presiona `Ctrl+C` o cierra la terminal.

## Estructura de archivos

```
chat-texto/
├── servidor.py   Servidor TCP: bind, listen, accept y bucle de chat.
├── cliente.py    Cliente TCP: connect y bucle de chat.
└── README.md     Este archivo.
```

## Manejo de errores y desconexión

- **Líneas vacías**: Se ignoran las líneas sin contenido antes de enviar.
- **Desconexión**: Si la conexión se interrumpe o el otro extremo se desconecta (`datos` vacíos o `OSError`), el bucle de recepción o envío finaliza limpiamente.
- **Hilos de recepción**: Se configuran como `daemon=True` para finalizar automáticamente cuando concluye la ejecución del hilo principal.
- **Cierre de sockets**: Los sockets se cierran al finalizar la función `main()`.

## Limitaciones conocidas

- Admite un cliente a la vez.
- No hay framing de mensajes: se asume texto corto de una línea. Dos mensajes enviados muy seguidos podrían leerse juntos en un mismo `recv`.
- El tráfico viaja en texto plano, sin cifrado.
