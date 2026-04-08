import os
import cv2
import numpy as np
from sklearn.model_selection import train_test_split

IMG_SIZE = 224
IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png")

MAX_IMAGES_PER_CLASS = 1000   # LIMIT TO SAVE MEMORY

data = []
labels = []

def load_images_recursively(base_folder, label):
    count = 0
    for root, dirs, files in os.walk(base_folder):
        for file in files:
            if count >= MAX_IMAGES_PER_CLASS:
                return

            if not file.lower().endswith(IMAGE_EXTENSIONS):
                continue

            img_path = os.path.join(root, file)
            image = cv2.imread(img_path)

            if image is None:
                continue

            image = cv2.resize(image, (IMG_SIZE, IMG_SIZE))
            image = image.astype("float32") / 255.0   # 🔥 FIX

            data.append(image)
            labels.append(label)
            count += 1

# Load images
load_images_recursively("data/real", label=0)
load_images_recursively("data/fake", label=1)

data = np.array(data, dtype="float32")
labels = np.array(labels)

print(f"Total images loaded: {len(data)}")

if len(data) == 0:
    raise ValueError("No images found. Check dataset paths.")

X_train, X_test, y_train, y_test = train_test_split(
    data, labels, test_size=0.2, random_state=42, stratify=labels
)

np.save("X_train.npy", X_train)
np.save("X_test.npy", X_test)
np.save("y_train.npy", y_train)
np.save("y_test.npy", y_test)

print("Phase 2 completed successfully.")
