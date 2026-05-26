import streamlit as st
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array
from PIL import Image
import json

# Load model
model = load_model("rice_leaf_disease_mobilenetv2.h5")

# Load class names
with open("class_names.json", "r") as f:
    class_names = json.load(f)

# Streamlit title
st.title("🌾 Rice Leaf Disease Detection")

st.write("Upload a rice leaf image to predict disease.")

# Upload image
uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Image",
        use_container_width=True
    )

    # Resize image
    image = image.resize((224, 224))

    # Convert image to array
    image_array = img_to_array(image)

    # Normalize
    image_array = image_array / 255.0

    # Add batch dimension
    image_array = np.expand_dims(image_array, axis=0)

    # Prediction
    prediction = model.predict(image_array)

    predicted_class = np.argmax(prediction)

    confidence = np.max(prediction)

    disease_name = class_names[predicted_class]

    # Output
    st.success(f"Disease: {disease_name}")

    st.info(f"Confidence Score: {confidence:.4f}")