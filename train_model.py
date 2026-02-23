import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

def train_models():
    # Load dataset
    dataset_path = os.path.join('dataset', 'ecg.csv')
    df = pd.read_csv(dataset_path)
    
    # Check for null values
    if df.isnull().sum().sum() > 0:
        print("Null values found. Filling with mean.")
        df.fillna(df.mean(), inplace=True)
    
    # Separate features and target
    X = df.drop('label', axis=1)
    y = df['label']
    
    # Normalize using MinMaxScaler
    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Split train/test (80/20)
    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
    
    # Train SVM (linear)
    svm_model = SVC(kernel='linear', probability=True, random_state=42)
    svm_model.fit(X_train, y_train)
    svm_pred = svm_model.predict(X_test)
    svm_acc = accuracy_score(y_test, svm_pred)
    print(f"SVM Accuracy: {svm_acc}")
    print("SVM Classification Report:")
    print(classification_report(y_test, svm_pred))
    
    # Train Random Forest
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    rf_pred = rf_model.predict(X_test)
    rf_acc = accuracy_score(y_test, rf_pred)
    print(f"Random Forest Accuracy: {rf_acc}")
    print("Random Forest Classification Report:")
    print(classification_report(y_test, rf_pred))
    
    # Save scaler
    joblib.dump(scaler, 'scaler.pkl')
    
    # Save models
    joblib.dump(svm_model, 'ecg_svm.pkl')
    joblib.dump(rf_model, 'ecg_rf.pkl')
    
    # Determine best model
    if svm_acc > rf_acc:
        best_model = 'SVM'
        joblib.dump(svm_model, 'ecg_model.pkl')
    else:
        best_model = 'Random Forest'
        joblib.dump(rf_model, 'ecg_model.pkl')
    
    print(f"Best model: {best_model} with accuracy {max(svm_acc, rf_acc)}")

if __name__ == "__main__":
    train_models()