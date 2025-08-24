from flask import Flask, request, jsonify
import joblib
import pandas as pd

# Load the saved model pipeline
model = joblib.load("best_random_forest_model.pkl")

app = Flask(__name__)

# Define the features expected in the input JSON
features = [
    'Product_Weight',
    'Product_Allocated_Area',
    'Product_MRP',
    'Product_Age',
    'Price_per_Weight',
    'Product_Sugar_Content',
    'Product_Type',
    'Store_Size',
    'Store_Location_City_Type',
    'Store_Type'
]

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Parse JSON input
        data = request.get_json(force=True)
        
        # Check if all features are present
        input_values = []
        missing_features = []
        for feature in features:
            if feature not in data:
                missing_features.append(feature)
            else:
                input_values.append(data[feature])
                
        if missing_features:
            return jsonify({
                'error': f'Missing features: {", ".join(missing_features)}'
            }), 400
        
        # Convert input to DataFrame
        input_df = pd.DataFrame([input_values], columns=features)
        
        # Predict using loaded model pipeline
        prediction = model.predict(input_df)[0]
        
        return jsonify({'predicted_sales': round(float(prediction), 2)})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Run app on all IP addresses, port 5000
    app.run(host='0.0.0.0', port=5000)
