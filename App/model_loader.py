import os
# pyrefly: ignore [missing-import]
import joblib
import pandas as pd
# pyrefly: ignore [missing-import]
import streamlit as st

@st.cache_resource
def load_model():
    """
    Loads the trained scikit-learn pipeline model.
    Cached by Streamlit to avoid loading it repeatedly.
    """
    # Path is relative to this file's directory to avoid absolute path issues
    current_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(current_dir, "energy_consumption_model.pkl")
    return joblib.load(model_path)

def predict_energy_consumption(model, inputs):
    """
    Feeds features into the model pipeline and returns raw prediction.
    inputs: dict with keys: 'Temperature', 'Humidity', 'SquareFootage',
            'Occupancy', 'RenewableEnergy', 'HVACUsage', 'LightingUsage'
    """
    df_in = pd.DataFrame([inputs])
    # Explicitly enforce correct columns and order
    feature_cols = [
        'Temperature',
        'Humidity',
        'SquareFootage',
        'Occupancy',
        'RenewableEnergy',
        'HVACUsage',
        'LightingUsage'
    ]
    df_in = df_in[feature_cols]
    prediction = model.predict(df_in)[0]
    return prediction

def calculate_panel_bounds(predicted_panels, mae=4.07, max_roof_panels=None):
    """
    Calculates the uncertainty range based on MAE and formats the display text.
    
    1. Take the model's raw prediction (predicted_panels).
    2. Calculate a range: lower_bound = predicted_panels - MAE, upper_bound = predicted_panels + MAE.
       Round both to the nearest whole panel.
    3. Enforce a minimum of 1 panel for lower_bound (can't recommend 0 or negative).
    4. Display to the user as: "Estimated need: {lower_bound}-{upper_bound} panels"
    5. Incorporates roof capacity if provided.
    """
    # Round to nearest whole panel (discrete units)
    lower_bound = int(round(predicted_panels - mae))
    upper_bound = int(round(predicted_panels + mae))
    
    # Enforce minimum of 1 panel
    lower_bound = max(1, lower_bound)
    upper_bound = max(1, upper_bound)
    
    # Safety check to ensure bounds order
    if upper_bound < lower_bound:
        upper_bound = lower_bound
        
    display_str = f"Estimated need: {lower_bound}-{upper_bound} panels"
    
    if max_roof_panels is not None:
        display_str += f" · Your roof fits up to {max_roof_panels}."
        
    return lower_bound, upper_bound, display_str
