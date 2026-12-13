# TechSteg

TechSteg is a simple Python tool that hides secret text messages inside PNG images without changing how the image looks to the human eye.

## How It Works

Digital images are made up of tiny dots called pixels, and each pixel has three color values: Red, Green, and Blue (ranging from 0 to 255).

1. **Turning Text into Bits:** TechSteg takes your secret message and converts every character into binary (`0`s and `1`s).
2. **Adding a Size Tag:** Before hiding your message, the tool attaches a small 4-byte number at the very beginning. This tells the decoder the exact length of your hidden message so it knows when to stop reading.
3. **Hiding in Pixels:** The tool goes through the image pixel by pixel and replaces the very last bit of each color value with a bit from your secret message. Changing the last bit only shifts a color value by 1 (for example, from `255` to `254`), which is completely invisible to the human eye.
4. **Saving as PNG:** The updated pixels are saved into a new `.png` file. PNG is used because it keeps every pixel exact without compressing or losing your hidden bits.
5. **Reading the Message:** When decoding, TechSteg reads the last bit of the first few pixels to find the size tag, reads that exact number of hidden bits, and turns them back into readable text.

## Requirements

* **Python 3**
* **Pillow** (for reading and saving PNG images)

Install Pillow using your terminal:

```bash
pip install pillow
```

## How to Use

1. Place a PNG image in the same folder as your script (or note its file path).
2. Run the script:

```bash
python stego.py
```

3. Choose an option from the menu:
   * **Option 1 (Encode):** Enter your secret text, the path to your original PNG image, and the name for the new output PNG image.
   * **Option 2 (Decode):** Enter the path to an encoded PNG image to reveal the hidden message.

## Current Features

* Hide plain text messages (including emojis and special characters) inside PNG images.
* Automatically checks if the chosen image is large enough to hold your message.
* Simple terminal menu to encode and decode images.

## Planned Updates

* Support for hiding whole files (like PDFs, documents, and ZIPs).
* Password protection to lock hidden data before embedding it.
