
import pandas as pd
import joblib

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Original training examples
original_data = [
    ("I am very happy today", "Positive"),
    ("This is wonderful news", "Positive"),
    ("I love this beautiful day", "Positive"),
    ("I feel great and excited", "Positive"),
    ("Everything is going perfectly", "Positive"),
    ("I enjoyed the celebration", "Positive"),
    ("This is an amazing experience", "Positive"),
    ("I am proud of my achievement", "Positive"),
    ("What a lovely surprise", "Positive"),
    ("I am feeling fantastic", "Positive"),

    ("I am very sad today", "Negative"),
    ("This is a terrible experience", "Negative"),
    ("I hate this situation", "Negative"),
    ("Everything is going wrong", "Negative"),
    ("I feel disappointed", "Negative"),
    ("This is very frustrating", "Negative"),
    ("I am upset about the result", "Negative"),
    ("What a horrible day", "Negative"),
    ("I feel lonely and unhappy", "Negative"),
    ("This news is heartbreaking", "Negative"),

    ("Today is an ordinary day", "Neutral"),
    ("The meeting starts at ten", "Neutral"),
    ("I went to the library", "Neutral"),
    ("The class begins tomorrow", "Neutral"),
    ("My book is on the table", "Neutral"),
    ("The bus arrived at noon", "Neutral"),
    ("I have an assignment today", "Neutral"),
    ("The shop closes at nine", "Neutral"),
    ("I am going to college", "Neutral"),
    ("The exam is next Monday", "Neutral"),
]

# 15 student-written training examples
student_data = [
    ("I am so happy with my marks", "Positive"),
    ("My friends made my day", "Positive"),
    ("I am excited for the holidays", "Positive"),
    ("Today was full of joy", "Positive"),
    ("I really enjoyed my college event", "Positive"),

    ("I am worried about my exam", "Negative"),
    ("I feel bad about my mistake", "Negative"),
    ("My day was disappointing", "Negative"),
    ("I am tired of these problems", "Negative"),
    ("I am unhappy with the result", "Negative"),

    ("My teacher gave us homework", "Neutral"),
    ("I have two classes today", "Neutral"),
    ("The train leaves at six", "Neutral"),
    ("I submitted my project yesterday", "Neutral"),
    ("My friend lives near the college", "Neutral"),
]

# Combine both datasets
all_data = original_data + student_data

df = pd.DataFrame(all_data, columns=["text", "mood"])

# Create machine learning pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2),
        sublinear_tf=True
    )),
    ("classifier", LogisticRegression(
        max_iter=1000,
        random_state=42
    ))
])

# Train model
model.fit(df["text"], df["mood"])

# Save trained model
joblib.dump(model, "model.pkl")

print("AI Model trained successfully!")
print("Total training sentences:", len(df))
print("Original examples:", len(original_data))
print("Student-written examples:", len(student_data))
print("Model saved as model.pkl")
