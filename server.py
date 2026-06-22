import socket

HOST = "127.0.0.1"
PORT = 8080

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    print(f'Listening on {HOST}:{PORT}')

    client_connection, client_address = server_socket.accept()
    with client_connection:
        print(client_connection)
        print(client_address)
        while True:
            data = client_connection.recv(1024)
            print(f'Received {data}')
            if not data:
                break
            client_connection.sendall(data)