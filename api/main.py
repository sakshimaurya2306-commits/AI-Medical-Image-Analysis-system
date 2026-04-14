from fastapi import FastAPI, UploadFile, File
import tensorflow as tf
from src.predict import predict_image

app = FastAPI()

# Load model
model = tf.keras.models.load_model("models/model_finetuned.h5")

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()
    
    # Since predict_image now returns a dictionary, we just capture it and return it!
    result = predict_image(model, image_bytes)
    
    return result