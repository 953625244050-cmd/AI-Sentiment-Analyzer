
# AI Sentiment Analyzer

## About
AI Sentiment Analyzer is a machine learning
web application that predicts the sentiment
of a user-entered sentence.

## Technologies Used
- HTML
- CSS
- JavaScript
- Python
- Flask
- Scikit-learn
- TF-IDF
- Logistic Regression

## Sentiment Categories
- Positive
- Negative
- Neutral

## Installation

1. Install Python.
2. Install the required packages:

   pip install -r requirements.txt

3. Train the machine learning model:

   python train_model.py

4. Start the Flask application:

   python app.py

5. Open your browser and visit:

   http://127.0.0.1:5000

## API
POST /analyze

Example request:

{
  "text": "I am very happy today"
}

Example response:

{
  "mood": "Positive"
}
