
# 🧠 AI-Powered Medical Image Analysis System

## 🚀 Project Overview

The **AI-Powered Medical Image Analysis System** is a deep learning-based computer vision project that analyzes medical images such as X-rays or MRI scans and predicts whether a patient is healthy or has a disease.

This project uses publicly available datasets and simulates real-world medical AI applications used in hospitals and diagnostic centers.

---

## 🎯 Problem Statement

Medical image diagnosis is:
- Time-consuming
- Requires expert radiologists
- Prone to human error under workload pressure

This project solves this problem using AI to:
- Automatically analyze medical images
- Detect diseases early
- Reduce human error
- Support doctors in diagnosis

---

## 🏥 Industry Relevance

This project is useful for:
- Hospitals
- Diagnostic labs
- Radiology departments
- Health-tech companies

Applications include:
- Pneumonia detection
- Tumor detection
- MRI scan analysis
- X-ray classification

---

## 🤖 How AI Helps

### Simple Explanation:
AI looks at medical images and tells whether a patient is healthy or sick.

### Technical Explanation:
A Convolutional Neural Network (CNN) learns patterns from labeled medical images and classifies new images based on learned features.

---

## 🔄 Workflow

1. Load dataset
2. Preprocess images
3. Build CNN model
4. Train model
5. Evaluate performance
6. Predict new images
7. Visualize results

---

## 🧰 Tech Stack

- Python
- TensorFlow / Keras
- NumPy
- Matplotlib
- OpenCV
- Scikit-learn

---

## 📂 Dataset

Public datasets used:
- Chest X-Ray Pneumonia Dataset (Kaggle)

Labels:
- Normal
- Disease


---

## 📁 Project Structure
```
EnvisionAI/
│
├── api/
│   └── main.py                 # FastAPI backend endpoints
├── app/
│   └── streamlit_app.py        # Streamlit frontend & UI logic
├── models/
│   └── model_finetuned.h5      # Final saved deep learning model
├── src/
│   ├── data_loader.py          # TF dataset prep & augmentation
│   ├── train.py                # Phase 1: Transfer learning script
│   ├── finetune.py             # Phase 2: Unfreezing and fine-tuning
│   ├── predict.py              # Prediction & preprocessing logic
│   └── gradcam.py              # Explainable AI heatmap generation
├── outputs/
│   ├── heatmaps/               # Saved Grad-CAM overlays
│   └── comparisons/            # Training loss/accuracy JSONs & UI screens
└── README.md
```


---

## ⚙️ Installation

### Step 1: Create virtual environment

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate

Step 2: Install dependencies
pip install tensorflow numpy matplotlib opencv-python scikit-learn

Step 3: Save requirements
tensorflow
numpy
matplotlib
opencv-python
scikit-learn


🚀 How to Run
Train model
python train.py

Run application
python app.py

Test prediction
python predict.py


📊 Output
Training accuracy graph
Validation accuracy graph
Confusion matrix
Prediction result:
Normal or Disease detected


🧪 Simulation Concept

Since real hospital data is not available:

Public datasets simulate real patients
X-rays simulate real medical scans
AI model acts as a diagnostic assistant


📈 Results
Accuracy: 85–95% (depends on dataset)
Fast prediction time
Lightweight CNN model


🧑‍💻 Features
Medical image classification
CNN deep learning model
Real-time prediction
Training visualization
Modular structure


📷 Screenshots 

```
### 📊 Dashboard
![Dashboard](outputs/heatmaps/dashboard1.jpeg)

---

![Dashboard](outputs/heatmaps/dashboard2.jpeg)


---

### 📈 Comparison
![Comparison](outputs/comparisons/Accuracy_graph.jpeg)

![Comparison](outputs/comparisons/Loss_graph.jpeg)

---
### Confusion Matrix

![Confusion matrix](outputs/graphs/confusion_matrix.jpeg)
```

---



⚠️ Disclaimer
This application is an AI prototype built strictly for educational, research, and portfolio purposes.
It is not an FDA-approved medical device and must not be used for actual diagnostic or clinical decision-making without the direct supervision of a licensed medical professional.

.
👩‍💻 Author

Sakshi Ramakabal Maurya B.Tech in Information Technology at K.j. Somaiya institute of technology

