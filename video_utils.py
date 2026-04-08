import cv2
import numpy as np

IMG_SIZE = 224
FRAME_SKIP = 30  # Analyze roughly 1 frame per second for a 30fps video

def process_image(image_bytes):
    """
    Decodes and prepares an image for model prediction.
    Returns:
       image_rgb: For display
       img_tensor: For prediction
       image_bgr: For Grad-CAM overlay
    """
    bytes_data = np.asarray(bytearray(image_bytes), dtype=np.uint8)
    image_bgr = cv2.imdecode(bytes_data, cv2.IMREAD_COLOR)
    image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
    
    img = cv2.resize(image_bgr, (IMG_SIZE, IMG_SIZE))
    img = img.astype("float32") / 255.0
    img_tensor = np.expand_dims(img, axis=0)
    
    return image_rgb, img_tensor, image_bgr

def process_video(video_path, model, progress_callback=None, status_callback=None):
    """
    Extracts frames from a video and predicts deepfake probability using batched inference.
    """
    cap = cv2.VideoCapture(video_path)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    preds = []
    evidence_frames = []
    frame_count = 0
    final_frame_bgr = None
    final_tensor = None
    batch_tensors = []
    BATCH_SIZE = 16
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        if frame_count % FRAME_SKIP == 0:
            if status_callback:
                status_callback(frame_count, total_frames)

            img = cv2.resize(frame, (IMG_SIZE, IMG_SIZE))
            img = img.astype("float32") / 255.0
            img_tensor = np.expand_dims(img, axis=0)
            
            batch_tensors.append(img_tensor)

            # Process prediction in batches instead of loop-by-loop overhead
            if len(batch_tensors) >= BATCH_SIZE:
                batch_data = np.vstack(batch_tensors)
                batch_preds = model.predict(batch_data, verbose=0)
                for p in batch_preds:
                    preds.append(float(p[0]))
                batch_tensors = []
            
            if len(evidence_frames) < 6:
                evidence_frames.append(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                
            final_frame_bgr = frame
            final_tensor = img_tensor

        frame_count += 1
        
        if progress_callback and total_frames > 0:
            progress_callback(min(frame_count / total_frames, 1.0))
            
    cap.release()
    
    # Process remaining frames
    if len(batch_tensors) > 0:
        batch_data = np.vstack(batch_tensors)
        batch_preds = model.predict(batch_data, verbose=0)
        for p in batch_preds:
            preds.append(float(p[0]))
    
    avg_pred = float(np.mean(preds)) if len(preds) > 0 else 0.0
    return preds, avg_pred, evidence_frames, final_frame_bgr, final_tensor
