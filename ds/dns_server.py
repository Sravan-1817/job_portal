import socket

# DNS dictionary to store domain names and their corresponding IP addresses
dns_entries = {
    'google.com': '142.250.217.78',
    'facebook.com': '31.13.71.36',
    'youtube.com': '142.250.186.78',
    'twitter.com': '104.244.42.193',
    'wikipedia.org': '208.80.154.171',
    'amazon.com': '176.32.98.166',
    'microsoft.com': '104.43.195.251',
    'netflix.com': '54.239.31.0',
    'instagram.com': '52.86.244.113',
    'yahoo.com': '98.136.144.138'
}

def handle_client(client_socket):
    request = client_socket.recv(1024).decode('utf-8')
    print(f"Received request for domain: {request}")

    # Retrieve IP address from DNS entries
    response = dns_entries.get(request, 'Domain not found')
    print(f"Responding with IP address: {response}")

    client_socket.send(response.encode('utf-8'))
    client_socket.close()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('localhost', 12345))
    server.listen(5)
    print('Server listening on port 12345...')

    while True:
        client_socket, client_address = server.accept()
        print(f'Connection from {client_address}')
        handle_client(client_socket)

if __name__ == "__main__":
    main()
