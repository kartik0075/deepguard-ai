import streamlit as st
import tensorflow as tf
import os

@st.cache_resource
def load_deepguard_model():
    """
    Loads and caches the DeepGuard TensorFlow model for efficient re-renders.
    """
    model_path = "deepguard_model.h5"
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file '{model_path}' not found in the current directory.")
    return tf.keras.models.load_model(model_path)

def get_system_health():
    """
    Retrieves the system status to be displayed in the UI.
    """
    try:
        model = load_deepguard_model()
        status = "Online"
    except Exception as e:
        status = "Offline"
        model = None
    
    return status, model
