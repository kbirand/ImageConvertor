import os
import shutil
from PIL import Image
import pillow_heif  # pip install pillow-heif
from tqdm import tqdm  # pip install tqdm

# Ask user for folders
input_folder = input("Enter the path to the input folder: ").strip('"')
output_folder = input("Enter the path to the output folder: ").strip('"')

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Enable HEIC/HEIF support
pillow_heif.register_heif_opener()

# Get list of files to process
files_to_process = [f for f in os.listdir(input_folder) if os.path.isfile(os.path.join(input_folder, f))]

# Process files with progress bar
for filename in tqdm(files_to_process, desc="Converting images", unit="file"):
    file_path = os.path.join(input_folder, filename)
    new_filename = os.path.splitext(filename)[0] + ".jpg"
    output_path = os.path.join(output_folder, new_filename)

    # Skip if already converted
    if os.path.exists(output_path):
        tqdm.write(f"Skipping (already exists): {new_filename}")
        continue

    try:
        # If it's already a JPG file, just copy it
        if filename.lower().endswith(('.jpg', '.jpeg')):
            shutil.copy2(file_path, output_path)
            tqdm.write(f"Copied: {filename} -> {new_filename}")
        else:
            # Convert other formats to JPG
            with Image.open(file_path) as img:
                # Handle transparency by adding white background
                if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
                    # Create white background
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    background.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
                    rgb_img = background
                else:
                    rgb_img = img.convert("RGB")  # Ensure JPG-compatible mode
                rgb_img.save(output_path, "JPEG", quality=95)
            tqdm.write(f"Converted: {filename} -> {new_filename}")
    except Exception as e:
        tqdm.write(f"Error processing {filename}: {e}")
