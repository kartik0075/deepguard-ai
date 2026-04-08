import pandas as pd
import numpy as np

def generate_threat_analytics(prediction_array):
    """
    Parses a sequence of predictions and returns formatted 
    DataFrames and sorting logic for Adaptive Dashboards.
    """
    if len(prediction_array) == 0:
        return pd.DataFrame(), 0.0, "low"

    df = pd.DataFrame(prediction_array, columns=["Probability"])
    avg_conf = float(np.mean(prediction_array))
    
    # Adaptive Sorting Flag: Determines which UI card order to show
    if avg_conf > 0.75:
        adaptive_state = "critical"
    elif avg_conf > 0.40:
        adaptive_state = "warning"
    else:
        adaptive_state = "safe"
        
    return df, avg_conf, adaptive_state
