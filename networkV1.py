import socket
import time
import struct
from main import bits_to_bytes, bytes_to_bits

def send():
    ip = input("Enter the ip: ").strip() or "127.0.0.1"
    port = int(input("Enter the port: "))
    text = input("Enter the text: ")
    text_bytes = text.encode('utf-8')
    text_bits = bytes_to_bits(text_bytes)
    print(text_bits)

    number_of_bits = str(len(text_bits))

    length_header_bytes = struct.pack(">I", len(text_bits))
    length_header_bits = bytes_to_bits(length_header_bytes)

    short_delay = 0.1
    long_delay = 0.5

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    for i in range(int(number_of_bits)):
        sock.sendto(b"ping", (ip, port))
        for bit in length_header_bits:
            if bit == "0":
                time.sleep(short_delay)
            elif bit == "1":
                time.sleep(long_delay)
            else:
                raise ValueError("Invalid bit!")
            sock.sendto(b"ping", (ip, port))
    try:
        sock.sendto(b"ping", (ip, port))
        for bit in text_bits:
            if bit == "0":
                time.sleep(short_delay)
            elif bit == "1":
                time.sleep(long_delay)
            else:
                raise ValueError("Invalid bit!")
            sock.sendto(b"ping", (ip, port))
        print(f"Sent {number_of_bits} number of bits. ")
    finally:
        sock.close()

def recieve():
    ip = input("Enter the ip: ").strip() or "127.0.0.1"
    port = int(input("Enter the port: "))
    cutoff = 0.3
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((ip, port))
    sock.settimeout(20)

    sock.recvfrom(1024)
    last_time = time.monotonic()
    length_header_bits = []
#Get the header bits 
    try:
        for i in range(32):
            sock.recvfrom(1024)
            now = time.monotonic()
            gap = now - last_time
            last_time = now
            if gap < cutoff:
                bit = "0"
            else:
                bit = "1"
            length_header_bits.append(bit)
        length_header_bits = "".join(length_header_bits)
        length_header_bytes = bits_to_bytes(length_header_bits)
        length_header = struct.unpack(">I", length_header_bytes)[0]
    except KeyboardInterrupt:
        print("Exiting!")
    except sock.timeout:
        print("Timed out!")
#Get the text bits
    sock.recvfrom(1024)
    last_time = time.monotonic()
    bits = []
    try:
        print(f"Listening on port {port} for {length_header} number of bits...")
        for i in range(length_header):
            sock.recvfrom(1024)
            now = time.monotonic()
            gap = now - last_time
            if gap < cutoff:
                bit = "0"
            else:
                bit = "1"
            bits.append(bit)
        text_bits = "".join(bits)
        text_bytes = bits_to_bytes(text_bits)
        text = text_bytes.decode('utf-8')
        print("The retrieved text is: ", text)
    except socket.timeout:
        print("Timed out!")
    finally:
        sock.close()

option = input("""
1. Send
2. Recieve
Option: """)

if option == "1":
    send()
elif option == "2":
    recieve()
