
#!/usr/bin/env python3

import cv2
import os

# Folder containing the original images
image_folder = "opencv_images"

# Camera angles
angles = [-30, -15, 0, 15, 30]

# Original images
image_files = ["apple.jpg", "car.jpg", "cat.jpg"]

# Create the output folder
output_folder = "opencv_images"
os.makedirs(output_folder, exist_ok=True)

# Load the original images
images = []

for filename in image_files:
    path = os.path.join(image_folder, filename)
    image = cv2.imread(path)

    if image is None:
        print(f"Could not load {filename}")
        continue

    images.append(image)

if len(images) != 3:
    raise RuntimeError("Could not load all three original images.")

# Generate five angle-specific images
for i, angle in enumerate(angles):

    # Select an image for each angle
    image = images[i % len(images)].copy()

    # Add angle label
    cv2.putText(
        image,
        f"Camera Angle: {angle} degrees",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # Save image
    output_path = os.path.join(output_folder, f"{angle}.png")
    cv2.imwrite(output_path, image)

    print(f"Created: {output_path}")

print("All five camera images created successfully!")

