import socket
import threading

host = "0.0.0.0" # Change host IP here
port = 5309

def messages(m):
    while True:
        servermessage = m.recv(1024)
        if not servermessage:
            print("Disconnected.")
            break
        print(f"{servermessage.decode()}")

clientsocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
clientsocket.connect((host, port))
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