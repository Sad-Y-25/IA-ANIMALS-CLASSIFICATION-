# 🐾 PetFinder - Animal Image Classification App

**PetFinder** is an AI-powered mobile application designed to classify animal species from images. [cite_start]Built as a Final Year Project (PFE) at **Ibn Tofaïl University**, it leverages a Convolutional Neural Network (CNN) for image recognition and the Kivy framework for a cross-platform mobile interface. [cite: 1, 3, 6, 1373]

## 📋 Table of Contents
- [About The Project](#about-the-project)
- [Dataset](#dataset)
- [Model Architecture](#model-architecture)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [Usage](#usage)
- [Results](#results)
- [Authors](#authors)

## 🚀 About The Project
The goal of this project is to automate the recognition of animal species using Deep Learning. [cite_start]The system processes an input image selected by the user, passes it through a trained CNN model, and outputs the predicted class with a confidence percentage via a mobile popup. [cite: 46, 1374, 1508]

## 📂 Dataset
[cite_start]The model was trained on a dataset containing **14,599 images**, balanced across **5 distinct classes**: [cite: 963, 990]

* [cite_start]🐎 **Horse** (Cheval) - 2649 images [cite: 992]
* [cite_start]🐕 **Dog** (Chien) - 4907 images [cite: 992]
* [cite_start]🐘 **Elephant** - 1442 images [cite: 992]
* [cite_start]🐑 **Sheep** (Mouton) - 1792 images [cite: 992]
* [cite_start]🐦 **Bird** (Oiseau) - 3809 images [cite: 992]

**Preprocessing:**
* [cite_start]Images resized to **224x224** pixels. [cite: 1239]
* [cite_start]Pixel values rescaled (1./255). [cite: 1216]
* [cite_start]Data augmentation: Rotation (40), Shear (0.2), Zoom (0.2), Horizontal Flip. [cite: 1217-1220]

## 🧠 Model Architecture
We utilized a **Convolutional Neural Network (CNN)** built with Keras (Sequential API). [cite_start]The architecture includes: [cite: 995-1010, 1293-1305]

1.  **Input Layer:** 224x224x3 (RGB Images)
2.  **Convolutional Blocks:**
    * Conv2D (64 filters, 3x3) + MaxPool2D (2x2)
    * Conv2D (64 filters, 3x3) + MaxPool2D (2x2)
    * Conv2D (128 filters, 3x3) + MaxPool2D (2x2)
    * Conv2D (128 filters, 3x3) + MaxPool2D (2x2)
3.  **Flatten Layer**
4.  **Fully Connected Layers:**
    * Dense (512 neurons, ReLU activation)
    * Output Dense (5 neurons, Softmax activation)

## 🛠 Technologies Used
* [cite_start]**Language:** Python [cite: 7]
* [cite_start]**Deep Learning:** TensorFlow, Keras [cite: 919, 930]
* [cite_start]**Data Processing:** Pandas, NumPy [cite: 1087, 1088]
* [cite_start]**Visualization:** Matplotlib, Seaborn [cite: 1084, 1086]
* [cite_start]**Mobile Interface:** Kivy [cite: 1384]


DATASET = https://www.kaggle.com/datasets/polyglo0t/animals