import socket

HOST = '127.0.0.1'
PORT = 12345
BUF_SIZE = 4096

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    try:
        string1 = input("Enter first string: ")
        string2 = input("Enter second string: ")

        message = f"{string1}|{string2}"

        print(f"[UDP Client] Sending: {message}")
        s.sendto(message.encode(), (HOST, PORT))

        data, server_addr = s.recvfrom(BUF_SIZE)

        print(f"[Server {server_addr}] Response: {data.decode()}")

    except Exception as e:
        print(f"[UDP Client] An error occurred: {e}")

print("[UDP Client] Done.")