import os
import joblib
import numpy as np
from sklearn.preprocessing import MinMaxScaler

def load_scaler():
    scaler_path = 'scaler.pkl'
    if os.path.exists(scaler_path):
        return joblib.load(scaler_path)
    else:
        raise FileNotFoundError("Scaler file not found. Please run train_model.py first.")

def load_model(model_type):
    if model_type == 'SVM':
        model_path = 'ecg_svm.pkl'
    elif model_type == 'Random Forest':
        model_path = 'ecg_rf.pkl'
    else:
        raise ValueError("Invalid model type. Choose 'SVM' or 'Random Forest'.")
    
    if os.path.exists(model_path):
        return joblib.load(model_path)
    else:
        raise FileNotFoundError(f"Model file {model_path} not found. Please run train_model.py first.")

def predict_ecg(features, model_type):
    scaler = load_scaler()
    model = load_model(model_type)
    
    # Scale features
    features_scaled = scaler.transform(np.array(features).reshape(1, -1))
    
    # Predict class
    prediction = model.predict(features_scaled)[0]
    
    # Predict probability
    if hasattr(model, 'predict_proba'):
        prob = model.predict_proba(features_scaled)[0]
        probability = max(prob) * 100  # Percentage
    else:
        # For SVM without probability, use decision function
        decision = model.decision_function(features_scaled)[0]
        probability = (1 / (1 + np.exp(-decision))) * 100  # Sigmoid approximation
    
    class_label = 'Normal' if prediction == 0 else 'Arrhythmia'
    
    return class_label, probability