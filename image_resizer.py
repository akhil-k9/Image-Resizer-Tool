import os
from PIL import Image

INPUT_FOLDER = "images_input"
OUTPUT_FOLDER = "images_output"

NEW_WIDTH = 800
NEW_HEIGHT = 600
OUTPUT_FORMAT = "PNG"

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

def resize_and_convert_image(input_path, output_path, width, height, format):
    try:
        with Image.open(input_path) as img:
            resized_img = img.resize((width, height))
            resized_img.save(output_path, format=format)
            print(f"Processed: {input_path} → {output_path}")
    except Exception as e:
        print(f"Error processing {input_path}: {e}")

def process_images():
    for filename in os.listdir(INPUT_FOLDER):
        if filename.lower().endswith((".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff")):
            input_path = os.path.join(INPUT_FOLDER, filename)
            output_filename = os.path.splitext(filename)[0] + f".{OUTPUT_FORMAT.lower()}"
            output_path = os.path.join(OUTPUT_FOLDER, output_filename)
            resize_and_convert_image(input_path, output_path, NEW_WIDTH, NEW_HEIGHT, OUTPUT_FORMAT)

if __name__ == "__main__":
    process_images()
    print("All images processed successfully!")
