# concat_client.py
import socket
import sys

HOST = '127.0.0.1'  # The server's hostname or IP address
PORT = 12345        # The port used by the server
BUF_SIZE = 4096     # Buffer size

# Create a TCP/IP socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    try:
        s.connect((HOST, PORT))
        print(f"[Client] Connected to {HOST}:{PORT}")

        # Get input from user
        string1 = input("Enter first string: ")
        string2 = input("Enter second string: ")

        # Format the message with a delimiter
        message = f"{string1}|{string2}"

        # Send the data
        print(f"[Client] Sending: {message}")
        s.sendall(message.encode())

        # Look for the response
        data = s.recv(BUF_SIZE)

        print(f"[Server] Response: {data.decode()}")

    except ConnectionRefusedError:
        print(f"[Client] Error: Connection refused. Is the server running?")
    except Exception as e:
        print(f"[Client] An error occurred: {e}")

print("[Client] Closing connection.")