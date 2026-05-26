# 🌾 Rice Leaf Disease Detection using Deep Learning

## 🚀 Project Overview

This project uses Deep Learning and Transfer Learning techniques to classify rice leaf diseases from images.

The system is capable of identifying:

* Leaf Smut
* Brown Spot
* Bacterial Leaf Blight

The project was developed using:

* Convolutional Neural Networks (CNN)
* MobileNetV2
* EfficientNetB0
* Streamlit Deployment

The primary goal of this project is to support early disease detection in agriculture using AI-powered image classification.

---

## 🎯 Objectives

* Automate rice leaf disease detection
* Reduce dependency on manual inspection
* Support early disease identification
* Build a scalable AI-based agricultural solution
* Compare CNN and Transfer Learning models

---

## 📂 Dataset

The dataset contains labeled rice leaf disease images belonging to three classes:

* Leaf Smut
* Brown Spot
* Bacterial Leaf Blight

### Image Specifications

* Image Size: `224 × 224`
* Multi-class image classification problem

---

## 🛠️ Technologies Used

* Python
* TensorFlow
* Keras
* NumPy
* Pandas
* Matplotlib
* OpenCV
* Streamlit
* Transfer Learning

---

## ⚙️ Project Workflow

1. Data Collection
2. Data Preprocessing
3. Data Augmentation
4. CNN Model Training
5. Transfer Learning Implementation
6. Fine-Tuning
7. Model Evaluation
8. Model Comparison
9. Streamlit Deployment

---

## 🧠 Models Used

### 🔹 Custom CNN

* Built a CNN model from scratch
* Learned disease-specific image features
* Moderate performance due to limited dataset size

### 🔹 MobileNetV2

* Lightweight pretrained model
* Better generalization capability
* Faster training and deployment
* Selected as the final deployment model

### 🔹 EfficientNetB0

* Advanced deep learning architecture
* Strong feature extraction capability
* Higher computational complexity

---

## 📊 Model Performance

| Model          | Accuracy |
| -------------- | -------- |
| Custom CNN     | 41.67%   |
| MobileNetV2    | 38.89%   |
| EfficientNetB0 | 33.33%   |

### 📌 Key Observation

Although the dataset size was limited, Transfer Learning models demonstrated better feature learning and deployment suitability.

MobileNetV2 was selected for deployment because of:

* Lightweight architecture
* Faster inference
* Better practical usability
* Lower overfitting risk

---

## 📈 Streamlit Web Application

The project includes a Streamlit-based web application that allows users to:

* Upload rice leaf images
* Predict disease category
* View prediction confidence

This makes the project interactive and deployment-ready.

---

## 🔍 Challenges Faced

Some challenges encountered during development:

* Limited dataset size
* Overfitting issues
* Similar visual disease patterns
* Image quality variations
* Model generalization limitations

These challenges provided valuable insights into real-world Deep Learning model development.

---

## 💡 Business Impact

This solution can help:

* Farmers detect diseases earlier
* Reduce crop losses
* Improve agricultural productivity
* Support AI-driven smart farming systems

The project demonstrates how Deep Learning can be applied to solve real-world agricultural problems.

---

## 🔮 Future Improvements

* Increase dataset size
* Improve model accuracy
* Add additional disease classes
* Deploy on cloud platforms
* Build mobile application integration
* Implement real-time disease detection

---

## 📁 Project Structure

```text
Rice-Leaf-Disease-Detection/
│
├── notebooks/
├── models/
├── app.py
├── images/
├── README.md
├── requirements.txt
```

---

## 👤 Author

**Tajuddin Shaikh**
Aspiring Data Scientist & AI Enthusiast

📧 Email: [shaikhtaj1124@gmail.com](mailto:shaikhtaj1124@gmail.com)
🔗 LinkedIn: (https://www.linkedin.com/in/taj-shaikh-9b0580302/)
