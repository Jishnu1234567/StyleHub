import pandas as pd

df = pd.read_csv('clothing_data.csv')

def get_recommendations(body_type, age, gender, style_preference, season=None, occasion=None, brand=None):
    filtered = df[df['body_type'] == body_type]

    # Apply filters
    if season:
        filtered = filtered[filtered['season'] == season]
    if occasion:
        filtered = filtered[filtered['occasion'] == occasion]
    if brand:
        filtered = filtered[filtered['brand'] == brand]

    # Match style and gender
    filtered = filtered[
        (filtered['style'].str.contains(style_preference, case=False)) &
        (filtered['gender'] == gender)
    ]

    # Return top 10 items
    return filtered.sample(10).to_dict('records')
