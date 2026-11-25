import socket

# server IP address and port
HOST, PORT = '127.0.0.1', 50007
# HOST = '127.0.0.1'
# PORT = 50007
DATA_SIZE = 1024

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print('Listening for connections...')
    while True:
        conn, addr = server.accept() # blocking
        print(f'Connection from {addr}')
        with conn:
            while True:
                data = conn.recv(DATA_SIZE) # blocking
                if not data:
                    break 
                print(f'Received: {data.decode()}')
                conn.sendall(data)
