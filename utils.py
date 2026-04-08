from datetime import datetime

def format_timestamp():
    """Returns a standardized 2026-format timestamp."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")

def get_explanation(confidence):
    """
    Provides a Conversational AI-style natural language explanation
    tailored to the model's output confidence.
    """
    prob = confidence * 100
    if prob > 75:
        return (
            "**High Confidence Threat Detected.**\n\n"
            "The neural engine has identified structural anomalies strongly correlated "
            "with GAN-based synthetic generation. Likely origin involves deep convolutional "
            "face replacement or heavy morphing."
        )
    elif prob > 40:
        return (
            "**Suspicious Artifacts Found.**\n\n"
            "Marginal inconsistencies noticed in pixel-level distribution. "
            "Often indicates basic manipulated compression bounds or low-tier deepfake interference. "
            "Manual review recommended."
        )
    else:
        return (
            "**Verified Authentic.**\n\n"
            "No adversarial manipulation patterns or GAN traits detected in the latent space analysis. "
            "The asset structural integrity remains intact."
        )
