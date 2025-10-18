import socket
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("localhost", 5005))
print("Servidor UDP escuchando en puerto 5005...")
while True:
    data, addr = server.recvfrom(1024)
    print(f"Mensaje de {addr}: {data.decode()}")
    server.sendto(b"Mensaje recibido", addr)