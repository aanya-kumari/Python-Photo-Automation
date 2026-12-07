
import os
import shutil

source_folder = "My_Photos"
destination_folder = "JPG_Files"

print("My Photo Automation Started!")

# Create destination folder if it does not exist
os.makedirs(destination_folder, exist_ok=True)

# Find and move JPG images
for filename in os.listdir(source_folder):
    if filename.lower().endswith((".jpg", ".jpeg")):
        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)

        shutil.move(source_path, destination_path)
        print(f"Moved: {filename}")

print("All JPG images have been moved successfully!")

