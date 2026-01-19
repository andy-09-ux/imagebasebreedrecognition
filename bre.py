import gradio as gr
import tensorflow as tf
import numpy as np
from PIL import Image

model = tf.keras.models.load_model("cattle_breed_model.h5")
class_names = ["dogu", "Breed2", "Breed3", "Breed4"]

def predict(img):
    img = img.resize((224,224))
    img = np.array(img)/255.0
    img = np.expand_dims(img, axis=0)
    predictions = model.predict(img)
    confidence = np.max(predictions)
    if confidence < 0.6:
        return "❌ Data not found: Breed not in dataset."
    else:
        breed = class_names[np.argmax(predictions)]
        return f"✅ Predicted Breed: {breed} (Confidence: {confidence:.2f})"

iface = gr.Interface(fn=predict, inputs=gr.Image(type="pil"), outputs="text")
iface.launch()
