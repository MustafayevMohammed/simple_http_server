import socket

HOST = '127.0.0.1'
PORT = 8080
MESSAGE = b'Hello, world'

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.connect((HOST, PORT))
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.sendall(MESSAGE)
    received_message = server_socket.recv(len(MESSAGE))
    print(received_message.decode())