import pandas as pd
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report

import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Input

print("Đang đọc dữ liệu...")

# ==========================
# ĐỌC DỮ LIỆU
# ==========================
df = pd.read_csv("Reviews.csv")

# Lấy ngẫu nhiên 350.000 review
df = df.sample(350000, random_state=42)

print("Số review:", len(df))

# ==========================
# TẠO NHÃN CẢM XÚC
# ==========================
def get_sentiment(score):
    if score <= 2:
        return "Negative"
    elif score == 3:
        return "Neutral"
    else:
        return "Positive"

df["Sentiment"] = df["Score"].apply(get_sentiment)

print("\nPhân bố nhãn:")
print(df["Sentiment"].value_counts())

# ==========================
# TF-IDF
# ==========================
print("\nĐang TF-IDF...")

vectorizer = TfidfVectorizer(max_features=2000)

X = vectorizer.fit_transform(df["Text"]).toarray()

# ==========================
# ENCODE NHÃN
# ==========================
encoder = LabelEncoder()
y = encoder.fit_transform(df["Sentiment"])

print("\nLabel mapping:")
for i, label in enumerate(encoder.classes_):
    print(i, "=", label)

# ==========================
# CHIA TRAIN / TEST
# ==========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTrain:", X_train.shape)
print("Test :", X_test.shape)

# ==========================
# ANN MODEL
# ==========================
model = Sequential([
    Input(shape=(2000,)),
    Dense(64, activation="relu"),
    Dense(32, activation="relu"),
    Dense(3, activation="softmax")
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

print("\n=== MODEL ===")
model.summary()

# ==========================
# TRAINING
# ==========================
print("\n=== TRAINING ===")

history = model.fit(
    X_train,
    y_train,
    epochs=5,
    batch_size=128,
    validation_split=0.1
)

# ==========================
# TESTING
# ==========================
print("\n=== TESTING ===")

loss, accuracy = model.evaluate(
    X_test,
    y_test
)

print(f"\nAccuracy = {accuracy:.4f}")

# ==========================
# CLASSIFICATION REPORT
# ==========================
print("\nĐang dự đoán trên tập test...")

y_pred = model.predict(X_test)

y_pred = y_pred.argmax(axis=1)

print("\n=== CLASSIFICATION REPORT ===")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=encoder.classes_
    )
)

# ==========================
# SAVE MODEL
# ==========================
print("\n=== SAVING MODEL ===")

# Lưu ANN
model.save("sentiment_model.keras")

# Lưu TF-IDF
with open("vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

# Lưu Label Encoder
with open("label_encoder.pkl", "wb") as f:
    pickle.dump(encoder, f)

print("Đã lưu thành công!")

print("\nCác file đã tạo:")
print("- sentiment_model.keras")
print("- vectorizer.pkl")
print("- label_encoder.pkl")