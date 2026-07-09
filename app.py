from flask import Flask, render_template, request

import pickle
import numpy as np

from tensorflow.keras.models import load_model

app = Flask(__name__)

# ==================================================
# LOAD MODEL
# ==================================================

print("Đang tải AI Model...")

model = load_model("sentiment_model.keras")

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

with open("label_encoder.pkl", "rb") as f:
    encoder = pickle.load(f)

print("AI sẵn sàng!")

# ==================================================
# PROJECT INFO
# ==================================================

MODEL_INFO = {
    "accuracy": "88.67%",
    "dataset_size": "350,000",
    "features": "2000",
    "algorithm": "Artificial Neural Network",
    "classes": 3
}

# ==================================================
# DATASET DISTRIBUTION
# ==================================================

DATASET_STATS = {
    "positive": 273575,
    "negative": 50090,
    "neutral": 26335
}

# ==================================================
# CLASSIFICATION REPORT
# ==================================================

MODEL_METRICS = {

    "negative_f1": 0.75,
    "neutral_f1": 0.45,
    "positive_f1": 0.94,

    "epochs": 5,

    "optimizer": "Adam",

    "loss":
    "Sparse Categorical Crossentropy",

    "best_class":
    "Positive",

    "hardest_class":
    "Neutral"

}

# ==================================================
# HISTORY
# ==================================================

history = []

# ==================================================
# ROUTE
# ==================================================

@app.route("/", methods=["GET", "POST"])
def home():

    sentiment = None
    confidence = None

    review_text = ""

    negative_prob = 0
    neutral_prob = 0
    positive_prob = 0

    sentiment_color = ""

    confidence_level = ""

    if request.method == "POST":

        review_text = request.form["review"]

        # TF-IDF
        X = vectorizer.transform(
            [review_text]
        ).toarray()

        # Predict
        prediction = model.predict(
            X,
            verbose=0
        )

        label_index = np.argmax(prediction)

        sentiment = encoder.inverse_transform(
            [label_index]
        )[0]

        # ==========================
        # PROBABILITIES
        # ==========================

        negative_prob = round(
            float(prediction[0][0]) * 100,
            2
        )

        neutral_prob = round(
            float(prediction[0][1]) * 100,
            2
        )

        positive_prob = round(
            float(prediction[0][2]) * 100,
            2
        )

        confidence = round(
            float(np.max(prediction)) * 100,
            2
        )

        # ==========================
        # COLOR
        # ==========================

        if sentiment == "Positive":
            sentiment_color = "positive"

        elif sentiment == "Neutral":
            sentiment_color = "neutral"

        else:
            sentiment_color = "negative"

        # ==========================
        # CONFIDENCE LEVEL
        # ==========================

        if confidence >= 90:
            confidence_level = "Very High"

        elif confidence >= 75:
            confidence_level = "High"

        elif confidence >= 60:
            confidence_level = "Medium"

        else:
            confidence_level = "Low"

        # ==========================
        # HISTORY
        # ==========================

        history.insert(
            0,
            {
                "review": review_text[:100],
                "sentiment": sentiment,
                "confidence": confidence
            }
        )

        history[:] = history[:10]

    return render_template(
        "index.html",

        sentiment=sentiment,
        confidence=confidence,

        negative_prob=negative_prob,
        neutral_prob=neutral_prob,
        positive_prob=positive_prob,

        confidence_level=confidence_level,
        sentiment_color=sentiment_color,

        review_text=review_text,

        history=history,

        model_info=MODEL_INFO,
        dataset_stats=DATASET_STATS,
        metrics=MODEL_METRICS
    )

# ==================================================
# RUN
# ==================================================

if __name__ == "__main__":
    app.run(debug=True)