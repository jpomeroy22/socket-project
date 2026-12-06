import socket
import threading

host = "127.0.0.1"
port = 5309

def messages(m):
    while True:
        clientmessage = m.recv(1024)
        if not clientmessage:
            print("Disconnected.")
            break
        print(f"Client: {clientmessage.decode()}")

serversocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
serversocket.bind((host, port))
serversocket.listen()

connection, address = serversocket.accept()
print(f"Connected to {address}, press 'q' to quit.")

thread = threading.Thread(target=messages, args=(connection,), daemon=True)
thread.start()

while True:
    servermessage = input("> ")
    if servermessage == "q":
        break
    connection.sendall(servermessage.encode())

connection.close()
serversocket.close()