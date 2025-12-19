import socket
HOST = '127.0.0.1'  
PORT = 12345        
BUF_SIZE = 4096     
print("[Server] Starting up...")
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOST, PORT))
    srv.listen(1)
    print(f"[Server] Listening on {HOST}:{PORT}")


    conn, addr = srv.accept()
    
    with conn:
        print(f"[Server] Connected by {addr}")
        
        try:
            data = conn.recv(BUF_SIZE)
            if not data:
                print("[Server] Client disconnected early.")
            else:
                received_text = data.decode()
                print(f"[Client] Sent: {received_text}")
                
                try:
                    string1, string2 = received_text.split('|')
                    
                    result = string1 + string2
                    
                    print(f"[Server] Concatenated result: {result}")
                    
                    conn.sendall(result.encode())
                    
                except ValueError:
                    print("[Server] Invalid data format from client.")
                    conn.sendall(b"Error: Invalid format.")

        except KeyboardInterrupt:
            print("\n[Server] Interrupted.")
        
        print(f"[Server] Closing connection with {addr}")