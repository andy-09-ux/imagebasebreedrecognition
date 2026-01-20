import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image

# Load model
model = tf.keras.models.load_model("cattle_breed_model.h5")

# Load class names
class_names = np.load("class_names.npy", allow_pickle=True)

# Test image
img = image.load_img("Orangutan.png", target_size=(224, 224))
img_array = image.img_to_array(img) / 255.0
img_array = np.expand_dims(img_array, axis=0)

# Predict
prediction = model.predict(img_array)
predicted_index = np.argmax(prediction)
breed = class_names[predicted_index]

print("Predicted Breed:", breed)
