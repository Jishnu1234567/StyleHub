import cv2
import numpy as np

def detect_body_shape(image_path):
    try:
        image = cv2.imread(image_path)

        if image is None:
            print("⚠️ Failed to load image.")
            return "Unknown"

        # Resize to standard size
        image = cv2.resize(image, (300, 600))

        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        # Apply Gaussian blur to smooth edges
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)

        # Use Canny edge detection
        edges = cv2.Canny(blurred, 50, 150)

        # Find contours
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        if not contours:
            print("⚠️ No contours found.")
            return "Unknown"

        # Take largest contour
        contour = max(contours, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(contour)
        aspect_ratio = float(w) / h

        # Shape classification (improved)
        if aspect_ratio < 0.4:
            return "Rectangle"
        elif aspect_ratio < 0.55:
            return "Hourglass"
        elif aspect_ratio < 0.7:
            return "Pear"
        else:
            return "Apple"

    except Exception as e:
        print(f"[Detection error]: {e}")
        return "Unknown"
