import tensorflow as tf
# from src.model import build_model
from src.model import build_model
from src.data_loader import get_data_loaders
import os
import numpy as np
import matplotlib.pyplot as plt
from sklearn.utils.class_weight import compute_class_weight

os.makedirs("models", exist_ok=True)
os.makedirs("outputs/graphs", exist_ok=True)

print("Loading datasets...")
train_data, val_data = get_data_loaders(data_dir="data", batch_size=32, img_size=(256, 256))

print("Calculating class weights...")
labels = np.concatenate([y for x, y in train_data], axis=0)
labels = np.argmax(labels, axis=1)

class_weights = compute_class_weight(
    class_weight='balanced',
    classes=np.unique(labels),
    y=labels
)
class_weights_dict = dict(enumerate(class_weights))

print("Building model...")
model = build_model(num_classes=6)

print("Starting training...")
history = model.fit(
    train_data, 
    validation_data=val_data, 
    epochs=15,
    class_weight=class_weights_dict
)

print("Saving model...")
model.save("models/model_finetuned.h5")

# 🔥 SAVE GRAPHS
print("Saving training graphs...")
plt.figure()
plt.plot(history.history['accuracy'], label='Train Accuracy')
plt.plot(history.history['val_accuracy'], label='Val Accuracy')
plt.legend()
plt.title("Accuracy")
plt.savefig("outputs/graphs/accuracy.png")

plt.figure()
plt.plot(history.history['loss'], label='Train Loss')
plt.plot(history.history['val_loss'], label='Val Loss')
plt.legend()
plt.title("Loss")
plt.savefig("outputs/graphs/loss.png")

print("🎉 Training complete and everything saved!")