Group: Jonathan Pomeroy

Requirements: Python 3, no extra libraries

How to run:
- Run the command "python server_program.py" on the server machine
- Run the command "python client_program.py" in a separate terminal for each client
- When prompted, enter the server's IP address:
    - if running on the same machine as the server: 127.0.0.1
    - run "ipconfig" on the server machine for running between computers
- Enter a user name for the chatroom

Usage:
- Server port 5309
- The server only relays messages
- Any number of clients can connect using the same client program
- Messages are sent to everyone in the chat
- Users are notified when someone joins or leaves the chat
- Type 'q' to quit

Notes:
- Both machines need to be on the same network
- The server machine may need to allow Python through Windows Firewall