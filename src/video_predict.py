import cv2
import numpy as np
import tensorflow as tf

IMG_SIZE = 224
FRAME_SKIP = 30  # ~1 frame per second

model = tf.keras.models.load_model("deepguard_model.h5")

def predict_video(video_path):
    cap = cv2.VideoCapture(video_path)
    predictions = []
    frame_count = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if frame_count % FRAME_SKIP == 0:
            frame = cv2.resize(frame, (IMG_SIZE, IMG_SIZE))
            frame = frame.astype("float32") / 255.0
            frame = np.expand_dims(frame, axis=0)

            pred = model.predict(frame, verbose=0)[0][0]
            predictions.append(pred)

        frame_count += 1

    cap.release()

    if len(predictions) == 0:
        print("No frames processed")
        return

    avg = np.mean(predictions)

    if avg > 0.5:
        print(f"FAKE VIDEO ({avg*100:.2f}%)")
    else:
        print(f"REAL VIDEO ({(1-avg)*100:.2f}%)")

# ---- TEST ----
predict_video("test_video.mp4")
