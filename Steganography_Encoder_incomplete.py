
from PIL import Image
import struct
import zlib


# ==========================================
# CONFIGURATION
# ==========================================

IMAGE_FOLDER = r"C:\Users\elmir\Downloads"

MAX_MESSAGE_SIZE = 256

MAGIC = b"STG1"

HEADER_SIZE = 10

PACKET_SIZE = HEADER_SIZE + MAX_MESSAGE_SIZE

BITS_PER_PACKET = PACKET_SIZE * 8


# ==========================================
# CONVERT BYTES INTO BINARY
# ==========================================

def bytes_to_bits(data):

    return [
        (byte >> shift) & 1
        for byte in data
        for shift in range(7, -1, -1)
    ]


# ==========================================
# ENCODER
# ==========================================

def encode_message(image_path, message, output_path):

    img = Image.open(image_path).convert("RGB")

    encoded = img.copy()

    width, height = encoded.size

    message_bytes = message.encode("utf-8")

    if len(message_bytes) > MAX_MESSAGE_SIZE:

        raise ValueError("Message exceeds 256 bytes.")

    # Generate checksum
    checksum = zlib.crc32(message_bytes)

    # Create message header
    header = struct.pack(
        ">4sHI",
        MAGIC,
        len(message_bytes),
        checksum
    )

    # Create complete packet
    packet = (
        header
        + message_bytes
        + bytes(MAX_MESSAGE_SIZE - len(message_bytes))
    )

    packet_bits = bytes_to_bits(packet)

    total_pixels = width * height

    copies = total_pixels // BITS_PER_PACKET

    if copies < 1:

        raise ValueError(
            "Image is too small for one complete message."
        )

    print("\n========== ENCODER ==========")

    print("Original image:", image_path)

    print("Message:", message)

    print("Available pixels:", total_pixels)

    print("Complete copies:", copies)

    # Embed repeated packets
    pixels = encoded.load()

    data_index = 0

    for y in range(height):

        for x in range(width):

            bit = packet_bits[
                data_index % BITS_PER_PACKET
            ]

            r, g, b = pixels[x, y]

            r = (r & ~1) | bit

            pixels[x, y] = (r, g, b)

            data_index += 1

    # Save encoded image
    encoded.save(output_path, format="PNG")

    print("\nEncoding successful!")

    print("Saved image:", output_path)

    print("Copies embedded:", copies)

    print("=============================\n")


# ==========================================
# RUN ENCODER
# ==========================================

original_image = IMAGE_FOLDER + r"\cleanphoto.png"

encoded_image = IMAGE_FOLDER + r"\cleanphoto_encoded.png"

message = "This is true Steganograpahy and this will solve the isses of AI content tricking people and they believe that slop is real. :)"

encode_message(
    original_image,
    message,
    encoded_image
)
