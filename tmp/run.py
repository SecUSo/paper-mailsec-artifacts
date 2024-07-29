from PIL import Image, ImageDraw
import pytesseract
import cv2
import numpy as np
import os
import random

def load_deception_techniques_map(file):
  out = dict()
  with open(file) as f:
    for line in f.readlines():
      print(line)
      id = line.split("-")[0]
      out[id + "-"] = line.strip()
  return out

deception_technique = None
def mask_text_in_image(input_image_path, output_image_path, text_to_mask_list, deception_techniques_mapping):
    global deception_technique
    # Open the image using Pillow
    image = Image.open(input_image_path)
    image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

    # Convert the image to grayscale
    gray = cv2.cvtColor(image_cv, cv2.COLOR_BGR2GRAY)

    # Use pytesseract to do OCR on the image
    data = pytesseract.image_to_data(gray, output_type=pytesseract.Output.DICT)

    draw = ImageDraw.Draw(image)

    # Loop through each detected text element
    for i, text in enumerate(data['text']):
        for id in deception_techniques_mapping.keys():
          if id.lower() in text.lower():
             deception_technique = deception_techniques_mapping[id]
             break
        for text_to_mask in text_to_mask_list:
          if text_to_mask.lower() in text.lower():
            # Get the bounding box coordinates
            x, y, w, h = data['left'][i], data['top'][i], data['width'][i], data['height'][i]
            # Draw a black rectangle over the text
            draw.rectangle([x, y, x + w, y + h], fill="black")

    dirname = os.path.dirname(output_image_path)
    filename = os.path.basename(output_image_path)
    filename_ext = filename.split(".")[-1]
    if deception_technique is not None:
      output_image_path = os.path.join(dirname, deception_technique + "_" + str(random.random()) + "." + filename_ext)

    # Save the modified image
    if output_image_path is not None:
        image.save(output_image_path)
    print(f"Saved masked image to {output_image_path}")

def show_image_and_wait(image_path):
    # Load the image using OpenCV
    image = cv2.imread(image_path)
    # Display the image in a window
    cv2.imshow('Image', image)
    # Wait until a key is pressed
    cv2.waitKey(0)
    # Close the window
    cv2.destroyAllWindows()

def process_images_in_directory(directory, *args, **kwargs):
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                image_path = os.path.join(root, file)
                print(f"Processing image: {image_path}")
                mask_text_in_image(image_path, image_path, *args, **kwargs)
#                show_image_and_wait(image_path)


# Example usage

process_images_in_directory("2024-07-25-mailsec", ["mveit", "maxime", "veit", "secuso"], load_deception_techniques_map("deception_techniques.txt"))
#mask_text_in_image("input_image.png", "output_image.png", ["mveit", "maxime", "veit", "secuso"])
