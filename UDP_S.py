import socket

HOST = '127.0.0.1'
PORT = 12345
BUF_SIZE = 4096

print("[UDP Server] Starting up...")

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind((HOST, PORT))
    print(f"[UDP Server] Listening on {HOST}:{PORT}")

    while True:
        try:
            data, addr = s.recvfrom(BUF_SIZE)
            
            if not data:
                continue

            received_text = data.decode()
            print(f"[Client {addr}] Sent: {received_text}")

            try:
                string1, string2 = received_text.split('|')
                result = string1 + string2
                print(f"[UDP Server] Concatenated result: {result}")
                
                s.sendto(result.encode(), addr)
                
            except ValueError:
                print("[UDP Server] Invalid data format.")
                s.sendto(b"Error: Invalid format.", addr)

        except KeyboardInterrupt:
            print("\n[UDP Server] Shutting down.")
            break
        except Exception as e:
            print(f"[UDP Server] An error occurred: {e}")