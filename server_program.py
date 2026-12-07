import socket
import threading

host = "127.0.0.1"
port = 5309

chatters = []

def broadcast(message, sender):
    for i in chatters:
        if i != sender:
            try:
                i.sendall(message.encode())
            except ConnectionError:
                pass

def messages(m):
    name = m.recv(1024).decode()
    broadcast(f"{name} has joined the chat.", m)
    print(f"{name} has joined the chat.") # server output

    while True:
        try:
            clientmessage = m.recv(1024)
        except ConnectionError:
            break
        if not clientmessage:
            break

        chat = f"{name}: {clientmessage.decode()}"
        broadcast(chat, m)
        print(chat) # testing to see server printout

    print(f"{name} disconnected.")
    broadcast(f"{name} has left the chat.", m)
    chatters.remove(m)
    m.close()




serversocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
serversocket.bind((host, port))
serversocket.listen()

while True:
    connection, address = serversocket.accept()
    chatters.append(connection)
    print(f"Connected to {address}")

    thread = threading.Thread(target=messages, args=(connection,), daemon=True)
    thread.start()