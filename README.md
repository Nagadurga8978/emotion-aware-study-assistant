📚 Emotion-Aware Study Assistant

🔍 Overview

Emotion-Aware Study Assistant is a Machine Learning-based web application that detects a student’s emotional state from text input and provides personalized study suggestions. The system improves focus, productivity, and mental well-being by recommending suitable actions based on detected emotions.

🎯 Problem Statement

Students often experience stress, boredom, confusion, or frustration while studying. These emotional states negatively affect concentration and academic performance. There is no intelligent system that automatically detects emotions and provides instant personalized guidance.

💡 Proposed Solution

This project uses Natural Language Processing (NLP) and Machine Learning techniques to classify student emotions from text input. Based on the detected emotion, the system provides personalized suggestions such as taking a short break, revising concepts, or staying motivated.

🧠 Features

Text-based emotion detection

Emotion classification using Logistic Regression

TF-IDF feature extraction

Personalized study suggestions

Interactive web interface using Streamlit

Model saved using .pkl files for deployment

🛠️ Technologies Used

Python

Scikit-learn

Pandas

NumPy

Streamlit

Joblib

📊 Dataset

Custom dataset with 200 labeled text samples

Emotions included:

Stress

Bored

Happy

Frustrated

Confused

Motivated

📈 Model Performance

Algorithm: Logistic Regression

Feature Extraction: TF-IDF

Train-Test Split: 80-20

Accuracy: Based on testing dataset

⚙️ How It Works

User enters text input.

Text is converted into numerical format using TF-IDF.

Logistic Regression model predicts the emotion.

System displays detected emotion.

A suitable suggestion is shown to the user.

🚀 Installation & Usage
Install Dependencies
pip install -r requirements.txt
Run the Application
streamlit run app.py
🌐 Live Demo
(https://emotion-aware-study-assistant-d8z8wfnhi7zsnubk7alqee.streamlit.app/)

🔮 Future Scope

Voice-based emotion detection

Facial emotion recognition

Study progress tracking

Mobile application development

Naga Durga
BSc Student
