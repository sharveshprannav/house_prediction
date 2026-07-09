import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Number of records to generate
n_samples = 1000

# Generate bedrooms (1 to 5)
bedrooms = np.random.choice([1, 2, 3, 4, 5], size=n_samples, p=[0.15, 0.35, 0.30, 0.15, 0.05])

# Generate bathrooms (1 to 4) depending on bedrooms
bathrooms = []
for bed in bedrooms:
    if bed == 1:
        bath = np.random.choice([1, 1.5, 2], p=[0.7, 0.2, 0.1])
    elif bed == 2:
        bath = np.random.choice([1, 1.5, 2, 2.5], p=[0.2, 0.3, 0.4, 0.1])
    elif bed == 3:
        bath = np.random.choice([2, 2.5, 3], p=[0.4, 0.4, 0.2])
    else:
        bath = np.random.choice([3, 3.5, 4], p=[0.4, 0.4, 0.2])
    bathrooms.append(bath)
bathrooms = np.array(bathrooms)

# Generate living rooms (1 to 3)
living_room = np.random.choice([1, 2, 3], size=n_samples, p=[0.6, 0.3, 0.1])

# Generate kitchens (1 to 2)
kitchen = np.random.choice([1, 2], size=n_samples, p=[0.9, 0.1])

# Generate area (square feet) dependent on bedrooms and bathrooms
area = []
for i in range(n_samples):
    # Base area calculation
    base_area = bedrooms[i] * 400 + bathrooms[i] * 150 + living_room[i] * 200 + kitchen[i] * 150
    # Add some random variation
    variation = np.random.randint(-150, 250)
    # Ensure minimum area is reasonable
    final_area = max(400, base_area + variation)
    area.append(final_area)
area = np.array(area)

# Generate target price using a realistic linear combination with some noise
# Price equation (in Rupees ₹):
# base price = 150,000
# per sqft price = 4,500
# per bedroom = 120,000
# per bathroom = 80,000
# per living room = 70,000
# per kitchen = 50,000
noise = np.random.normal(0, 75000, n_samples)
price = (
    150000 
    + (area * 4500) 
    + (bedrooms * 120000) 
    + (bathrooms * 80000) 
    + (living_room * 70000) 
    + (kitchen * 50000) 
    + noise
)

# Ensure prices are integers and reasonable
price = np.round(price).astype(int)

# Create DataFrame
df = pd.DataFrame({
    'bedrooms': bedrooms,
    'bathrooms': bathrooms,
    'living_room': living_room,
    'kitchen': kitchen,
    'area': area,
    'price': price
})

# Save to CSV
df.to_csv('house_price.csv', index=False)
print(f"Dataset generated successfully with {n_samples} rows and saved to 'house_price.csv'.")
print("\nSample Data:")
print(df.head())
