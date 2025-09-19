import socket

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('localhost', 12345))
    
    message = 'hi! server'
    print(f"Sent to server: {message}")
    client.send(message.encode('utf-8'))
    
    response = client.recv(4096).decode('utf-8')
    print(f"Received from server: {response}")
    
    client.close()

if __name__ == "__main__":
    main()