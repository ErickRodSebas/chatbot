import socket

HOST = '127.0.0.1'
PUERTO = 12345

def main():
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((HOST, PUERTO))
        print("Conectado. Escribe tu pregunta (o 'salir' para terminar).")
        while True:
            pregunta = input("Tú: ").strip()
            if not pregunta:
                continue
            if pregunta.lower() == "salir":
                break
            cliente.send(pregunta.encode('utf-8'))

            data = cliente.recv(1024)
            if not data:
                print("Conexión cerrada por el servidor.")
                break
            print("Erick:", data.decode('utf-8'))
    except ConnectionRefusedError:
        print("No se pudo conectar con el servidor. ¿Está ejecutándose?")
    except KeyboardInterrupt:
        print("\nInterrumpido por el usuario.")
    finally:
        try:
            cliente.close()
        except:
            pass

if __name__ == "__main__":
    main()
