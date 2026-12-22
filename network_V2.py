import struct
import time
import socket
from main import bits_to_bytes, bytes_to_bits

def send(ip, port):
    text = input("Enter the text to send: ")
    text_bytes = text.encode('utf-8')
#Get the length header bits
    length_header_bytes = struct.pack(">I", len(text_bytes))
    length_header_bits = bytes_to_bits(length_header_bytes)
#Get the text bits
    text_bits = bytes_to_bits(text_bytes)
#Full payload
    payload = length_header_bits + text_bits
#Send the payload
    short_delay = 0.1
    long_delay = 0.5

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        print(f"Sending the text to {ip} on port {port}")
        sock.sendto(b"ping", (ip, port))
        for bit in payload:
            if bit == "0":
                time.sleep(short_delay)
            elif bit == "1":
                time.sleep(long_delay)
            else:
                raise ValueError("Invalid bit!")
            sock.sendto(b"ping", (ip, port))
    finally:
        sock.close()

def recieve(ip, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    cutoff = 0.3
    try:
        sock.bind((ip, port))
        sock.settimeout(30)
        length_header_bits = []
        sock.recvfrom(1024)
        last_time = time.monotonic()
        print(f"Listening on port {port}...")
        for i in range(32):
            sock.recvfrom(1024)
            now = time.monotonic()
            gap = now - last_time
            last_time = now
            if gap < cutoff:
                bit = "0"
                length_header_bits.append(bit)
            else:
                bit = "1"
                length_header_bits.append(bit)
#Length of the text(length header)
        length_header_bits = "".join(length_header_bits)
        length_header_bytes = bits_to_bytes(length_header_bits)
        length_header = struct.unpack(">I", length_header_bytes)[0]
#Get the text bits
        text_bits = []
        for i in range(length_header * 8):
            sock.recvfrom(1024)
            now = time.monotonic()
            gap = now - last_time
            last_time = now
            if gap < cutoff:
                bit = "0"
                text_bits.append(bit)
            else:
                bit = "1"
                text_bits.append(bit)
        text_bits = "".join(text_bits)
        text_bytes = bits_to_bytes(text_bits)
        text = text_bytes.decode('utf-8')
        print("""The retrieved text is:
        """, text)
    except KeyboardInterrupt:
        print("Exiting!")
    except socket.timeout:
        print("Timed out!")
    finally:
        sock.close()
#Get the text

#MAIN

if __name__ == "__main__":
    choice = input("Network StegTech\n1. Send\n2. Recieve\n3. Exit:\nChoose an option: ")
    if choice == "1":
        ip = input("Enter the ip: (Enter to use default{127.0.0.1}): ").strip() or "127.0.0.1"
        port = int(input("Enter the port: "))
        send(ip, port)
    elif choice == "2":
        ip = input("Enter the ip: (Enter to use default{127.0.0.1}): ").strip() or "127.0.0.1"
        port = int(input("Enter the port to listen on: "))
        recieve(ip, port)
    elif choice == "3":
        print("Quitting.")
        raise SystemExit
    else:
        raise ValueError("Invalid Input!")
