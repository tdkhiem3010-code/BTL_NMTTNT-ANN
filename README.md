# 🧠 AI Sentiment Analysis on Product Reviews

> Artificial Neural Network (ANN) + TF-IDF + Flask Web Application

---

## 📌 Giới thiệu

Đây là project môn **Trí tuệ nhân tạo** với đề tài:

> **Sentiment Analysis on Product Reviews**

Mục tiêu của hệ thống là phân tích cảm xúc của các bình luận sản phẩm và phân loại thành **3 nhóm**:

- 😊 Positive
- 😐 Neutral
- 😠 Negative

Sau khi huấn luyện mô hình, hệ thống được triển khai thành một ứng dụng Web bằng **Flask**, cho phép người dùng nhập bình luận và nhận kết quả phân tích ngay lập tức.

---

# 🎯 Mục tiêu

- Tiền xử lý dữ liệu văn bản.
- Chuyển đổi văn bản thành vector bằng TF-IDF.
- Xây dựng mô hình ANN.
- Dự đoán cảm xúc bình luận.
- Triển khai Web Application.

---

# 🗂 Dataset

Dataset sử dụng:

Amazon Fine Food Reviews

Reviews.csv

Thông tin:

- Khoảng **568,454** bình luận
- Được đánh giá từ **1 → 5 sao**

Quy đổi nhãn:

| Score | Sentiment |
|--------|-----------|
| 1 - 2 | Negative |
| 3 | Neutral |
| 4 - 5 | Positive |

Do giới hạn phần cứng (RAM 8GB), mô hình được huấn luyện trên **350,000** mẫu được lấy ngẫu nhiên từ toàn bộ dataset.

---

# ⚙️ Công nghệ sử dụng

- Python
- Flask
- TensorFlow / Keras
- Scikit-learn
- Pandas
- NumPy
- HTML
- CSS
- JavaScript

---

# 🧠 Quy trình hoạt động


Product Review
        │
        ▼
Data Preprocessing
        │
        ▼
TF-IDF Vectorization
        │
        ▼
Artificial Neural Network
        │
        ▼
Softmax Output
        │
        ▼
Positive / Neutral / Negative


---

# 📂 Cấu trúc project


.
│
├── app.py
├── predict.py
├── train_ann.py
├── explore_data.py
│
├── Reviews.csv
├── sentiment_model.keras
├── vectorizer.pkl
├── label_encoder.pkl
│
├── templates
│   └── index.html
│
└── static
    ├── style.css
    ├── script.js
    └── logo.png


---

# 📄 Chức năng các file

### train_ann.py

- Đọc dữ liệu
- Gán nhãn cảm xúc
- TF-IDF
- Train ANN
- Đánh giá Accuracy
- In Classification Report
- Lưu Model

---

### predict.py

Cho phép dự đoán trực tiếp trên Terminal.

Ví dụ:


Input:

This product is amazing.

Output:

Positive


---

### app.py

Khởi chạy Web Application bằng Flask.

Chức năng:

- Load AI Model
- Nhập bình luận
- Hiển thị kết quả
- Hiển thị xác suất từng lớp
- Lưu lịch sử dự đoán

---

### explore_data.py

Khám phá dataset:

- Kích thước dữ liệu
- Phân bố nhãn
- Thống kê cơ bản

---

# 🧠 Mô hình ANN

Kiến trúc:


Input (2000 Features)

↓

Dense (64, ReLU)

↓

Dense (32, ReLU)

↓

Dense (3, Softmax)


Loss Function:


Sparse Categorical Crossentropy


Optimizer:


Adam


---

# 📊 Kết quả

Accuracy đạt khoảng:


88% ~ 89%


Mô hình nhận diện khá tốt hai lớp:

- Positive
- Negative

Trong khi lớp Neutral có độ chính xác thấp hơn do dữ liệu bị mất cân bằng.

---

# 🌐 Giao diện Web

Web Application cho phép:

- Nhập bình luận
- Phân loại cảm xúc
- Hiển thị độ tin cậy (Confidence)
- Hiển thị xác suất của từng lớp
- Lưu lịch sử dự đoán

---

# 🚀 Hướng dẫn chạy project

## 1. Cài thư viện

bash
pip install tensorflow pandas numpy scikit-learn flask


---

## 2. Huấn luyện mô hình

bash
python train_ann.py


Sinh ra:


sentiment_model.keras

vectorizer.pkl

label_encoder.pkl


---

## 3. Chạy Web

bash
python app.py


Sau đó truy cập:


http://127.0.0.1:5000


---

## 4. Chạy bằng Terminal

bash
python predict.py


---

# 📝 Demo

## ✅ Positive

### Demo 1


This product is amazing and works perfectly.


Kết quả mong đợi:


Positive


---

### Demo 2


Excellent quality. I will definitely buy it again.


Kết quả mong đợi:


Positive


---

## 😐 Neutral

### Demo 3


The package arrived yesterday and everything was normal.


Kết quả mong đợi:


Neutral


---

### Demo 4


The product is exactly as described.


Kết quả mong đợi:


Neutral


---

## ❌ Negative

### Demo 5


Very disappointed. It stopped working after one day.


Kết quả mong đợi:


Negative


---

### Demo 6


Terrible quality. I want a refund.


Kết quả mong đợi:


Negative


---

# ⚠️ Hạn chế

Mô hình hiện tại sử dụng TF-IDF kết hợp ANN nên vẫn còn một số hạn chế:

- Khó hiểu được ngữ cảnh phức tạp.
- Chưa xử lý tốt các câu mang tính mỉa mai (sarcasm).
- Độ chính xác của lớp Neutral còn thấp do dữ liệu mất cân bằng.
- Chưa hiểu sâu các mối quan hệ ngữ nghĩa như các mô hình Transformer hiện đại.

---

# 🔮 Hướng phát triển

Một số hướng cải tiến trong tương lai:

- Sử dụng n-gram trong TF-IDF.
- Bổ sung xử lý phủ định (Negation Handling).
- Cân bằng dữ liệu bằng Class Weight hoặc Oversampling.
- So sánh ANN với các mô hình như LSTM, BERT hoặc RoBERTa.
- Tối ưu số lượng đặc trưng TF-IDF.
- Mở rộng dữ liệu huấn luyện để tăng khả năng tổng quát hóa.

---

# 👨‍💻 Tác giả

Project được thực hiện nhằm phục vụ môn học **Trí tuệ nhân tạo (Artificial Intelligence)** với mục tiêu xây dựng một hệ thống phân loại cảm xúc dựa trên kỹ thuật **TF-IDF kết hợp Artificial Neural Network (ANN)** và triển khai thành ứng dụng Web bằng Flask.