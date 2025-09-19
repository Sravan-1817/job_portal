import socket

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('localhost', 12345))
    server.listen(1)
    print('Server listening on port 12345...')

    while True:
        client_socket, client_address = server.accept()
        print(f'Connection from {client_address}')

        message = client_socket.recv(4096).decode('utf-8')
        print(f"Received from client: {message}")

        response = 'Hello Client!'
        print(f"Sent to client: {response}")
        client_socket.send(response.encode('utf-8'))

        client_socket.close()

if __name__ == "__main__":
    main()
