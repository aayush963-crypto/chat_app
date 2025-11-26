import socket
import threading

clients = []

def handle(client):
    while True:
        try:
            msg = client.recv(1024)
            broadcast(msg, client)
        except:
            clients.remove(client)
            break

def broadcast(message, client_socket):
    for client in clients:
        if client != client_socket:
            client.send(message)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 5000))
server.listen()

print("Server running...")

while True:
    client_socket, addr = server.accept()
    print("Connected:", addr)
    clients.append(client_socket)
    thread = threading.Thread(target=handle, args=(client_socket,))
    thread.start()
