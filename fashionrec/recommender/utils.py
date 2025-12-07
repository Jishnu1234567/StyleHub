import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import os

# Load model once globally
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'models', 'body_shape_classifier.h5')
body_shape_model = tf.keras.models.load_model(MODEL_PATH)

# Class labels — adjust if your folders differ
CLASS_NAMES = ['Apple', 'Hourglass', 'Pear', 'Rectangle', 'Inverted']

def detect_body_shape(img_path):
    try:
        img = image.load_img(img_path, target_size=(150, 150))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0) / 255.0

        preds = body_shape_model.predict(img_array)
        predicted_class = CLASS_NAMES[np.argmax(preds[0])]

        return predicted_class
    except Exception as e:
        print(f"[ERROR] Body shape detection failed: {e}")
        return "Unknown"
