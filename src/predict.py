import cv2
import numpy as np
import tensorflow as tf

IMG_SIZE = 224

# Load trained model
model = tf.keras.models.load_model("deepguard_model.h5")

# Load ONE test image (change filename)
image_path = "test.jpg"

image = cv2.imread(image_path)
image = cv2.resize(image, (IMG_SIZE, IMG_SIZE))
image = image.astype("float32") / 255.0
image = np.expand_dims(image, axis=0)

prediction = model.predict(image)[0][0]

if prediction > 0.5:
    print(f"FAKE IMAGE ({prediction*100:.2f}%)")
else:
    print(f"REAL IMAGE ({(1-prediction)*100:.2f}%)")
