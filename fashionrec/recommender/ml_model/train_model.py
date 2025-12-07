import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import NearestNeighbors
import joblib
import os

# Path to styles.csv
csv_path = os.path.join('recommender', 'data', 'styles.csv')

# Load styles.csv
df = pd.read_csv(csv_path, on_bad_lines='skip', encoding='utf-8')

# Filter out rows with missing values
df = df.dropna(subset=['id', 'gender', 'masterCategory', 'subCategory', 'baseColour', 'season', 'usage'])

# Rename columns
df = df.rename(columns={
    'id': 'image_id',
    'masterCategory': 'category',       # ← THIS IS THE FIELD USED IN profile.style_preference
    'subCategory': 'subcategory',
    'baseColour': 'color',
    'usage': 'fit'
})

df['body_type'] = 'unknown'
df['image_path'] = df['image_id'].astype(str) + '.jpg'

df = df[['gender', 'category', 'color', 'fit', 'season', 'body_type', 'image_path', 'image_id']]

# Encode categorical fields
encoders = {}
for col in ['gender', 'category', 'color', 'fit', 'season', 'body_type']:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

# Save encoders
os.makedirs('ml_model', exist_ok=True)
joblib.dump(encoders, 'ml_model/encoders.pkl')

# Train model
features = df[['gender', 'category', 'color', 'fit', 'season', 'body_type']]
model = NearestNeighbors(n_neighbors=5)
model.fit(features)

# Save model and data
joblib.dump(model, 'ml_model/recommendation_model.pkl')
joblib.dump(df, 'ml_model/item_data.pkl')
