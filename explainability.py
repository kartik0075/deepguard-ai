import cv2
import numpy as np
import tensorflow as tf
import traceback

def generate_gradcam_heatmap(model, image_tensor, class_index=0):
    """
    Generates a Grad-CAM heatmap as an Optional Explainability Module
    WITHOUT altering the core prediction logic.
    """
    try:
        # Find the last convolutional layer dynamically for generality
        last_conv_layer = None
        for layer in reversed(model.layers):
            if isinstance(layer, tf.keras.layers.Conv2D):
                last_conv_layer = layer
                break
                
        if last_conv_layer is None:
            return None # Fallback to placeholder if no conv layer found

        # Create a model that maps the input image to the activations
        # of the last conv layer as well as the output predictions
        grad_model = tf.keras.models.Model(
            [model.inputs], 
            [last_conv_layer.output, model.output]
        )

        with tf.GradientTape() as tape:
            conv_outputs, predictions = grad_model(image_tensor)
            loss = predictions[:, class_index]

        # Extract gradients
        grads = tape.gradient(loss, conv_outputs)
        
        # Pool the gradients over the height and width
        pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))
        
        conv_outputs = conv_outputs[0]
        heatmap = conv_outputs @ pooled_grads[..., tf.newaxis]
        heatmap = tf.squeeze(heatmap)

        # Normalize the heatmap
        heatmap = tf.maximum(heatmap, 0) / tf.math.reduce_max(heatmap)
        return heatmap.numpy()

    except Exception:
        # Failsafe to preserve Trust layout routing if strict layer architecture rejects Grad-cam
        return None 

def apply_heatmap_overlay(original_bgr_img, heatmap_array, alpha=0.4):
    """
    Overlays the Grad-CAM heatmap over the original image format.
    """
    if heatmap_array is None:
        return None
        
    try:
        heatmap = cv2.resize(heatmap_array, (original_bgr_img.shape[1], original_bgr_img.shape[0]))
        heatmap = np.uint8(255 * heatmap)
        heatmap = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)
        
        superimposed_img = cv2.addWeighted(heatmap, alpha, original_bgr_img, 1-alpha, 0)
        return cv2.cvtColor(superimposed_img, cv2.COLOR_BGR2RGB)
    except Exception:
        return None
