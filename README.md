# ECG Prediction Web Application

An AI-powered web application for predicting heart conditions from ECG features using machine learning models (SVM and Random Forest).

## 🚀 Features

- **Machine Learning Models**: Support for both SVM (Support Vector Machine) and Random Forest classifiers
- **Real-time Prediction**: Input ECG features manually and get instant predictions
- **Probability Scores**: View confidence levels for each prediction
- **Database Storage**: All predictions stored in MySQL database with timestamps
- **Responsive UI**: Clean, Bootstrap-based interface
- **Error Handling**: Robust error handling for invalid inputs and system failures
- **Model Training**: Separate script for training and evaluating models

## 🛠 Tech Stack

- **Backend**: Python 3.10+, Flask
- **Frontend**: HTML, Bootstrap 5, CSS
- **Machine Learning**: scikit-learn, pandas, numpy
- **Database**: SQLite (built-in)
- **Model Persistence**: joblib

## 📋 Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

## 🔧 Installation

1. **Clone or download the project**
   ```bash
   cd ecg_prediction
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Database Setup**
   - The application uses SQLite (built-in with Python)
   - No additional database setup required - database file will be created automatically

## 🎯 Model Training

Train the machine learning models using the provided dataset:

```bash
python train_model.py
```

This will:
- Load the ECG dataset from `dataset/ecg.csv`
- Preprocess and normalize the data
- Train SVM and Random Forest models
- Evaluate model performance
- Save trained models and scaler as pickle files

## 🚀 Running the Application

1. **Start the Flask web server**
   ```bash
   python app.py
   ```

2. **Open your browser and navigate to**
   ```
   http://localhost:5000
   ```

## 📖 Usage

### Making Predictions

1. **Access the Home Page**: Open the application in your browser
2. **Enter ECG Features**: Input the 10 heart disease risk factors with appropriate values:
   - Age: 25-80 years
   - Sex: 0 (Female) or 1 (Male)
   - Chest Pain Type: 1-4 (see dataset section for details)
   - Resting Blood Pressure: 90-200 mm Hg
   - Serum Cholesterol: 100-600 mg/dl
   - Fasting Blood Sugar: 0 (Normal) or 1 (High >120 mg/dl)
   - Resting ECG: 0-2 (see dataset section for details)
   - Maximum Heart Rate: 70-200 bpm
   - Exercise Induced Angina: 0 (No) or 1 (Yes)
   - ST Depression: 0.0-6.0
3. **Select Model**: Choose between SVM or Random Forest
4. **Predict**: Click the "Predict" button to get results

### Prediction Results

The result page displays:
- **Predicted Class**: Normal or Arrhythmia
- **Probability Score**: Confidence percentage of the prediction
- **Selected Model**: Which model was used
- **Input Summary**: All entered feature values

## 📊 Dataset

The application uses a sample ECG/heart disease dataset with the following 10 features:

1. **Age** (years) - Patient's age
2. **Sex** (0=Female, 1=Male) - Gender of the patient
3. **Chest Pain Type** (1-4) - Type of chest pain experienced
   - 1 = Typical Angina
   - 2 = Atypical Angina
   - 3 = Non-anginal Pain
   - 4 = Asymptomatic
4. **Resting Blood Pressure** (mm Hg) - Resting blood pressure
5. **Serum Cholesterol** (mg/dl) - Cholesterol level
6. **Fasting Blood Sugar** (>120 mg/dl: 1=Yes, 0=No) - Blood sugar level
7. **Resting ECG Results** (0-2) - Resting electrocardiographic results
   - 0 = Normal
   - 1 = ST-T Abnormality
   - 2 = Left Ventricular Hypertrophy
8. **Maximum Heart Rate Achieved** - Maximum heart rate during exercise
9. **Exercise Induced Angina** (1=Yes, 0=No) - Angina induced by exercise
10. **ST Depression Induced by Exercise** - ST depression during exercise

**Target**: Binary classification (0 = Normal/No Disease, 1 = Arrhythmia/Heart Disease)

## 🗄 Database Schema

The SQLite database contains a `predictions` table:

```sql
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY,
    feature_values TEXT,
    predicted_class TEXT,
    probability REAL,
    model_used TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## 🏗 Project Structure

```
ecg_prediction/
│
├── app.py                    # Main Flask application
├── train_model.py           # Model training script
├── requirements.txt         # Python dependencies
├── README.md               # Project documentation
│
├── dataset/
│   └── ecg.csv             # ECG dataset
│
├── templates/
│   ├── index.html          # Home page with input form
│   └── result.html         # Prediction results page
│
├── static/
│   └── style.css           # Custom CSS styles
│
├── utils/
│   ├── model_utils.py      # Model loading and prediction utilities
│   └── db_utils.py         # Database connection and operations
│
└── *.pkl 
└── .gitignore                  # Saved models and scaler (generated)
```

## 🔍 Model Performance

Based on the training data:
- **SVM Accuracy**: ~89%
- **Random Forest Accuracy**: ~89%
- **Best Model**: Random Forest (selected automatically)

## 🛡 Error Handling

The application includes comprehensive error handling for:
- Invalid or missing input values
- Model loading failures
- Database connection issues
- File not found errors

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

For issues or questions:
- Check the error logs in the terminal
- Ensure MySQL is running and credentials are correct
- Verify all dependencies are installed
- Check that model files exist (run `train_model.py` first)

## 🔄 Future Enhancements

- Add more ML models (Neural Networks, XGBoost)
- Implement user authentication
- Add prediction history dashboard
- Support for CSV file uploads
- Real-time ECG sensor integration
- Advanced visualization of predictions

## 📷 Screenshots

![Home Page](screenshots/homepage.png)
![Result](screenshots/resultpage.png)