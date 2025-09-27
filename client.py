import socket

HOST = '127.0.0.1'  # IP do servidor
PORT = 5000         # Porta do servidor

# Cria o socket (IPv4, TCP)
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Conecta ao servidor
client_socket.connect((HOST, PORT))
print(f"Conectado ao servidor {HOST}:{PORT}")

try:
    while True:
        # Pega entrada do usuário
        message = input("Você: ")
        if message.lower() in ["sair", "exit", "quit"]:
            print("Encerrando conexão...")
            break

        # Envia para o servidor
        client_socket.send(message.encode('utf-8'))

        # Aguarda resposta
        data = client_socket.recv(1024).decode('utf-8')
        print(f"Servidor: {data}")

except KeyboardInterrupt:
    print("\nConexão encerrada pelo usuário.")
finally:
    client_socket.close()