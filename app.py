from flask import Flask, render_template, request, redirect, url_for
from utils.model_utils import predict_ecg
from utils.db_utils import insert_prediction, create_table
import json

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form data
        features = []
        for i in range(1, 11):  # Assuming 10 features
            value = request.form.get(f'feature{i}')
            if value is None or value == '':
                raise ValueError(f"Missing value for feature{i}")
            features.append(float(value))
        
        model_type = request.form.get('model')
        if model_type not in ['SVM', 'Random Forest']:
            raise ValueError("Invalid model type")
        
        # Predict
        predicted_class, probability = predict_ecg(features, model_type)
        
        # Store in database
        feature_values = json.dumps(features)
        success = insert_prediction(feature_values, predicted_class, probability, model_type)
        if not success:
            print("Warning: Failed to insert prediction into database")
        
        # Render result
        return render_template('result.html', 
                             predicted_class=predicted_class, 
                             probability=probability, 
                             model_used=model_type, 
                             features=features)
    
    except ValueError as e:
        return render_template('index.html', error=str(e))
    except Exception as e:
        return render_template('index.html', error="An error occurred during prediction.")

if __name__ == '__main__':
    # Create database table if not exists
    create_table()
    app.run(debug=True)