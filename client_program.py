import socket
import threading

host = input("Enter the server's IP address: ")
port = 5309

def messages(m):
    while True:
        try:
            clientmessage = m.recv(1024)
        except ConnectionError:
            break
        if not clientmessage:
            break

        print(f"{clientmessage.decode()}")
    print("Disconnected.")

    # while True:
    #     servermessage = m.recv(1024)
    #     if not servermessage:
    #         print("Disconnected.")
    #         break
    #     print(f"{servermessage.decode()}")

clientsocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    clientsocket.connect((host, port))
except OSError:
    print("Could not connect to the server.")
    exit()

print("Connected to the server, press 'q' to quit.")

name = input("Enter your name: ")
clientsocket.sendall(name.encode())

thread = threading.Thread(target=messages, args=(clientsocket,), daemon=True)
thread.start()

while True:
    clientmessage = input("")
    if clientmessage == "q":
        break
    clientsocket.sendall(clientmessage.encode())

clientsocket.close()