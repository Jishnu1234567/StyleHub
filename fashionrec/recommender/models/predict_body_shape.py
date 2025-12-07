import os
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load the model
model_path = os.path.join(os.path.dirname(__file__), 'body_shape_classifier.h5')
model = load_model(model_path)

# Class labels (order depends on subfolder names used during training)
class_names = ['apple', 'pear', 'hourglass', 'rectangle', 'inverted_triangle']  # Update to match your folders

def predict_body_shape(img_path):
    img = image.load_img(img_path, target_size=(150, 150))
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    predictions = model.predict(img_array)
    predicted_class = class_names[np.argmax(predictions[0])]
    confidence = round(100 * np.max(predictions[0]), 2)

    return predicted_class, confidence

# Example usage (for testing):
if __name__ == "__main__":
    test_img = "path/to/test/image.jpg"
    if os.path.exists(test_img):
        label, conf = predict_body_shape(test_img)
        print(f"Predicted Body Shape: {label} ({conf}%)")
    else:
        print("❌ Test image not found.")
