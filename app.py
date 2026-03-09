from flask import Flask, request, jsonify, render_template
import tensorflow as tf
import numpy as np
from PIL import Image
import io
import os

app = Flask(__name__)

# Load the trained model
model_path = "stacked_mango_model.h5"
if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model file '{model_path}' not found.")

model = tf.keras.models.load_model(model_path)
print("Model loaded successfully!")

# Class labels mapping
class_indices = {
    0: "Anthracnose",
    1: "Bacterial Canker",
    2: "Cutting Weevil",
    3: "Die Back",
    4: "Gall Midge",
    5: "Healthy",
    6: "Powdery Mildew",
    7: "Sooty Mould"
}

def preprocess_image(image):
    image = image.resize((224, 224)) 
    image = np.array(image) / 255.0  
    image = np.expand_dims(image, axis=0)  
    return image

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/detect', methods=['POST'])
def detect():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    image = Image.open(io.BytesIO(file.read()))
    processed_image = preprocess_image(image)

    prediction = model.predict(processed_image)
    predicted_class = class_indices[np.argmax(prediction)]
    confidence = np.max(prediction) * 100

    return jsonify({"result": predicted_class, "confidence": round(float(confidence), 2)})  # Convert confidence to float

if __name__ == "__main__":
    app.run(debug=True)
