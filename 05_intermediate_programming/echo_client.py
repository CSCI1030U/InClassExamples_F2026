import socket

# server IP address and port
HOST, PORT = '127.0.0.1', 50007
DATA_SIZE = 1024

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT)) # blocking
    client.sendall('Hello server!'.encode())
    reply = client.recv(DATA_SIZE) # blocking
    print(f'Server response: {reply.decode()}')
    
