import socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 6000))
server.listen(1)
print("Servidor TCP escuchando en puerto 6000...")
conn, addr = server.accept()
print("Conexión desde:", addr)
while True:
    data = conn.recv(1024)
    if not data:
        break
print("Recibido:", data.decode())
conn.sendall(b"Mensaje recibido por TCP")
conn.close()