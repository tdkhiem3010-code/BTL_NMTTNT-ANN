import pickle
import numpy as np

from tensorflow.keras.models import load_model

# ==========================
# LOAD MODEL
# ==========================
print("Đang tải model...")

model = load_model("sentiment_model.keras")

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

with open("label_encoder.pkl", "rb") as f:
    encoder = pickle.load(f)

print("Tải thành công!")

# ==========================
# NHẬP REVIEW
# ==========================
review = input("\nNhập review: ")

# TF-IDF
X = vectorizer.transform([review]).toarray()

# Dự đoán
prediction = model.predict(X)

label_index = np.argmax(prediction)

sentiment = encoder.inverse_transform([label_index])[0]

# ==========================
# KẾT QUẢ
# ==========================
print("\nKết quả:")

print("Sentiment =", sentiment)

print("\nXác suất:")

for i, label in enumerate(encoder.classes_):
    print(
        f"{label}: {prediction[0][i]*100:.2f}%"
    )