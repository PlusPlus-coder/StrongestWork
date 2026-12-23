'''
This is the firs attempt to, first, understand what Steganography is, but also find how what I need to do to be able to decode an image.
- I use highlighted this image all over and the coded message has been ruined.
- However I did highlighted dots at random ares of the image, bearly noticable, and he coded message had not been ruined. 
This means that the code is hidden at a specific random place on the image and if that gets tampered with, the whole message is ruined. 
This means that to avoid these kinds of malpractices, the code must be everywhere and covering the whole image of single repeated messages
so if one gets tampered with, the consistency survives and they can represent the message.

'''
from PIL import Image


def decode_message(image_path):

    # Open the encoded image
    img = Image.open(image_path).convert("RGB")

    width, height = img.size

    binary_message = ""

    # Extract the least significant bit
    for y in range(height):
        for x in range(width):

            r, g, b = img.getpixel((x, y))

            binary_message += str(r & 1)

    # Convert binary into bytes
    extracted_bytes = bytearray()

    for i in range(0, len(binary_message) - 7, 8):

        byte = binary_message[i:i+8]

        extracted_bytes.append(int(byte, 2))

    # Convert bytes into text
    decoded_data = extracted_bytes.decode(
        "utf-8", errors="replace"
    )

    # Find the ending marker
    if "###END###" in decoded_data:

        message = decoded_data.split("###END###", 1)[0]

        return message

    return "No hidden message found."


# Run the decoder
image_path = r"C:\Users\elmir\Downloads\munam.png"

result = decode_message(image_path)

print("Decoded message:", result)

# format to use for any image: r"C:\Users\[name5]\[file location\[image name].[format]]"
