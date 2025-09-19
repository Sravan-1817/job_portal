import socket

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('localhost', 12345))
    
    domain_name = input("Enter the domain name: ")
    print(f"Requesting IP address for domain: {domain_name}")
    client.send(domain_name.encode('utf-8'))
                
    response = client.recv(1024).decode('utf-8')
    print(f"Received IP address: {response}")

    client.close()

if __name__ == "__main__":
    main()
