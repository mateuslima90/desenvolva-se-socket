import socket
import threading

HOST = '127.0.0.1'
PORT = 5000

def handle_client(client_socket, addr):
    print(f"Novo cliente conectado: {addr}")
    while True:
        try:
            data = client_socket.recv(1024).decode('utf-8')
            if not data:
                break  # cliente fechou a conexão
            print(f"Mensagem de {addr}: {data}")

            # Responde de volta para o cliente
            client_socket.send(f"Echo: {data}".encode('utf-8'))
        except ConnectionResetError:
            break
    print(f"Conexão encerrada com {addr}")
    client_socket.close()

def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)  # até 5 conexões na fila
    print(f"Servidor escutando em {HOST}:{PORT}")

    while True:
        client_socket, addr = server_socket.accept()
        # Cria uma thread para cada cliente
        client_thread = threading.Thread(target=handle_client, args=(client_socket, addr))
        client_thread.start()

if __name__ == "__main__":
    main()