import struct
from PIL import Image

def bytes_to_bits(data):
    bit_string = ""
    for byte in data:
        binary_chunk = format(byte, '08b')
        bit_string = bit_string + binary_chunk
    return bit_string

def bits_to_bytes(bit_string):
    number = []
    for i in range(0, len(bit_string), 8):
        splice = bit_string[i:i+8]
        num = int(splice, 2)
        number.append(num)
    return bytes(number)

def encode_text(image_path, secret_text, output_path):
    img = Image.open(image_path).convert('RGB')
    pixels = list(img.getdata())

    text_bytes = secret_text.encode('utf-8')

    length_indicator = struct.pack('>I', len(text_bytes))

    full_payload = length_indicator + text_bytes
    bits_to_hide = bytes_to_bits(full_payload)

    total_available_bits = len(pixels) * 3
    if len(bits_to_hide) > total_available_bits:
        raise ValueError("The entered text is too long for this image")

    new_pixels = []
    bit_index = 0
    total_bits = len(bits_to_hide)

    for pixel in pixels:
        r, g, b = pixel
        channels = [r, g, b]
        for i in range(3):
            if bit_index < total_bits:
                color_binary = format(channels[i], '08b')
                new_color_binary = color_binary[:-1] + bits_to_hide[bit_index]
                channels[i] = int(new_color_binary, 2)
                bit_index += 1
        new_pixels.append((channels[0], channels[1], channels[2]))
    encoded_img = Image.new('RGB', img.size)
    encoded_img.putdata(new_pixels)
    encoded_img.save(output_path, format='PNG')
    print("Message successfully hidden in", output_path)

def decode_text(image_path):
    img = Image.open(image_path).convert('RGB')
    pixels = (img.getdata())

    extracted_bits = ""
    for pixel in pixels:
        for channel in pixel:
            color_binary = format(channel, '08b')
            extracted_bits = extracted_bits + color_binary[-1]

    header_bits = extracted_bits[:32]
    header_bytes = bits_to_bytes(header_bits)
    message_length = struct.unpack(">I", header_bytes)[0]

    total_message_bits = message_length * 8
    message_bits = extracted_bits[32 : 32 + total_message_bits]
    message_bytes = bits_to_bytes(message_bits)
    secret_text = message_bytes.decode('utf-8')
    return secret_text

if __name__ == "__main__":
    print("---------- TechSteg -----------")
    option = input(""" 
    1. Encode text in image
    2. Decode image

    Enter your option: """)
    if option == "1":
        secret_text = input("Enter the text you want to hide in the image: ")
        image_path = input("Enter the image path: ")
        output_path = input("Enter the output path: ")
        encode_text(image_path, secret_text, output_path)
    elif option == "2":
        image_path = input("Enter the image path: ")
        secret = decode_text(image_path)
        print("Secret text = ", secret)