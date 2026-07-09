import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

def train_model():
    print("Loading dataset...")
    # Load the dataset
    df = pd.read_csv('house_price.csv')
    
    # Separate features and target
    X = df[['bedrooms', 'bathrooms', 'living_room', 'kitchen', 'area']]
    y = df['price']
    
    # Split into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print(f"Training set size: {X_train.shape[0]} rows")
    print(f"Testing set size: {X_test.shape[0]} rows")
    
    # Initialize the Linear Regression model
    model = LinearRegression()
    
    # Train the model
    model.fit(X_train, y_train)
    print("Model training complete.")
    
    # Make predictions on test set
    y_pred = model.predict(X_test)
    
    # Evaluate model performance
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print("\nModel Evaluation Metrics (Test Set):")
    print(f"Mean Absolute Error (MAE): Rs.{mae:,.2f}")
    print(f"R-squared (R2) Score: {r2:.4f}")
    
    # Print the model coefficients to see how well it learned the formula
    print("\nModel Parameter Coefficients:")
    features = X.columns
    for feature, coef in zip(features, model.coef_):
        print(f"  {feature}: Rs.{coef:,.2f}")
    print(f"  Intercept: Rs.{model.intercept_:,.2f}")
    
    # Save the model
    model_filename = 'model.pkl'
    joblib.dump(model, model_filename)
    print(f"\nModel saved successfully as '{model_filename}'")

if __name__ == "__main__":
    train_model()
