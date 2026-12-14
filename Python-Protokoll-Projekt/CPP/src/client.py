import socket

HOST, PORT = "127.0.0.1", 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall("Hallo vom Client".encode("utf-8"))
    print("Antwort:", s.recv(1024).decode("utf-8"))