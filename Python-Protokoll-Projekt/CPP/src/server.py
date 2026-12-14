import socket

HOST, PORT = "127.0.0.1", 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen()
    print(f"Server lauscht auf {HOST}:{PORT}")
    conn, addr = s.accept()
    with conn:
        print("Verbunden mit", addr)
        data = conn.recv(1024)
        print("Empfangen:", data.decode("utf-8"))
        conn.sendall("Hallo vom Server".encode("utf-8"))