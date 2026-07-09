from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import joblib
import os

app = Flask(__name__)

# Load the trained model
MODEL_PATH = 'model.pkl'
model = None

if os.path.exists(MODEL_PATH):
    try:
        model = joblib.load(MODEL_PATH)
        print("Machine Learning model loaded successfully.")
    except Exception as e:
        print(f"Error loading model: {e}")
else:
    print("Warning: model.pkl not found! Please run train_model.py first.")

def format_indian_rupee(number):
    """
    Formats a number to Indian Rupee (₹) numbering system (Lakhs, Crores).
    Example: 7675000 -> ₹76,75,000
    """
    if number < 0:
        return "₹0"
    
    # Round to nearest integer
    num_str = str(int(round(number)))
    
    if len(num_str) <= 3:
        return f"₹{num_str}"
    
    last_three = num_str[-3:]
    remaining = num_str[:-3]
    
    groups = []
    while len(remaining) > 0:
        if len(remaining) >= 2:
            groups.append(remaining[-2:])
            remaining = remaining[:-2]
        else:
            groups.append(remaining)
            remaining = ""
            
    # Reverse groups to restore correct order (since we collected right-to-left)
    groups.reverse()
    formatted = ",".join(groups) + "," + last_three
    return f"₹{formatted}"

@app.route('/')
def home():
    """Renders the homepage."""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Accepts house details, predicts price, and returns formatted prediction."""
    if model is None:
        return jsonify({
            'success': False,
            'error': 'ML model is not loaded. Please contact administrator.'
        }), 500
        
    try:
        # Get JSON data from request
        data = request.get_json()
        if not data:
            return jsonify({'success': False, 'error': 'No input data provided'}), 400
            
        # Extract inputs
        try:
            bedrooms = float(data.get('bedrooms'))
            bathrooms = float(data.get('bathrooms'))
            living_room = float(data.get('living_room'))
            kitchen = float(data.get('kitchen'))
            area = float(data.get('area'))
        except (ValueError, TypeError):
            return jsonify({'success': False, 'error': 'All inputs must be numeric values.'}), 400

        # Backend validations
        if any(v <= 0 for v in [bedrooms, bathrooms, living_room, kitchen, area]):
            return jsonify({'success': False, 'error': 'All inputs must be positive non-zero values.'}), 400
            
        # Create DataFrame with exact column names as the training phase
        # to ensure the scikit-learn model maps features correctly
        input_data = pd.DataFrame(
            [[bedrooms, bathrooms, living_room, kitchen, area]],
            columns=['bedrooms', 'bathrooms', 'living_room', 'kitchen', 'area']
        )
        
        # Predict house price
        predicted_price_raw = model.predict(input_data)[0]
        
        # Clip negative predictions to 0 just in case of anomalous out-of-distribution inputs
        predicted_price_raw = max(0, predicted_price_raw)
        
        # Format price in Indian Rupee format
        predicted_price_formatted = format_indian_rupee(predicted_price_raw)
        
        return jsonify({
            'success': True,
            'price_raw': float(predicted_price_raw),
            'price_formatted': predicted_price_formatted,
            'inputs': {
                'bedrooms': bedrooms,
                'bathrooms': bathrooms,
                'living_room': living_room,
                'kitchen': kitchen,
                'area': area
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f"Prediction failed: {str(e)}"
        }), 500

if __name__ == '__main__':
    # Render provides a PORT environment variable; fall back to 5000 for local dev
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
