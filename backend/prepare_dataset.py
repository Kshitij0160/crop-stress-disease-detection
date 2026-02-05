import os
import shutil
import random

SOURCE_DIR = r"C:\Users\Kshitij\Downloads\archive (1)\plantvillage dataset\color"
TARGET_DIR = "dataset"

TRAIN_RATIO = 0.8
IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png")

os.makedirs(os.path.join(TARGET_DIR, "train"), exist_ok=True)
os.makedirs(os.path.join(TARGET_DIR, "val"), exist_ok=True)

def clean_name(folder_name):
    # Tomato___Late_blight → Tomato_Late_Blight
    return folder_name.replace("___", "_").replace("__", "_").replace(" ", "_")

for class_folder in os.listdir(SOURCE_DIR):
    class_path = os.path.join(SOURCE_DIR, class_folder)

    if not os.path.isdir(class_path):
        continue

    images = [
        f for f in os.listdir(class_path)
        if f.lower().endswith(IMAGE_EXTENSIONS)
    ]

    if len(images) < 10:
        continue

    random.shuffle(images)

    split_index = int(len(images) * TRAIN_RATIO)
    train_images = images[:split_index]
    val_images = images[split_index:]

    class_name = clean_name(class_folder)

    train_class_dir = os.path.join(TARGET_DIR, "train", class_name)
    val_class_dir = os.path.join(TARGET_DIR, "val", class_name)

    os.makedirs(train_class_dir, exist_ok=True)
    os.makedirs(val_class_dir, exist_ok=True)

    for img in train_images:
        shutil.copy(
            os.path.join(class_path, img),
            os.path.join(train_class_dir, img)
        )

    for img in val_images:
        shutil.copy(
            os.path.join(class_path, img),
            os.path.join(val_class_dir, img)
        )

    print(f"✔ Processed {class_name} | Train: {len(train_images)} | Val: {len(val_images)}")

print("\n✅ Dataset preparation completed.")
