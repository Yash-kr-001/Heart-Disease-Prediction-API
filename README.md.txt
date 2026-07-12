# Heart Disease Prediction API using Flask & Docker

## 📌 Project Overview

This project deploys a Machine Learning model for Heart Disease Prediction using Flask. The trained model is exposed through a REST API and containerized using Docker for easy deployment.

---

## 🚀 Features

- Predicts heart disease using a trained ML model
- REST API built with Flask
- Docker container support
- JSON request and response
- Easy local deployment

---

## 📂 Project Structure

```
Model Deployment - API & Containerization/
│
├── app.py
├── model.pkl
├── requirements.txt
├── Dockerfile
├── sample_request.json
└── README.md
```

---

## 🛠 Technologies Used

- Python
- Flask
- Pandas
- Scikit-learn
- Joblib
- Docker

---

## ▶️ Run Locally

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the Flask application

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000
```

---

## 🐳 Run with Docker

### Build the Docker image

```bash
docker build -t heart-disease-api .
```

### Run the Docker container

```bash
docker run -p 5000:5000 heart-disease-api
```

Open:

```
http://127.0.0.1:5000
```

---

## 📤 Example Request

Endpoint:

```
POST /predict
```

Sample JSON:

```json
{
    "age": 63,
    "trestbps": 145,
    "chol": 233,
    "thalch": 150,
    "oldpeak": 2.3,
    "sex_Male": true,
    "cp_atypical angina": false,
    "cp_non-anginal": false,
    "cp_typical angina": false,
    "fbs_True": true,
    "restecg_normal": false,
    "restecg_st-t abnormality": false,
    "exang_True": false,
    "slope_flat": false,
    "slope_upsloping": false
}
```

---

## 📥 Example Response

```json
{
    "prediction": 0
}
```

---

## 📷 Demo

- Flask API running successfully
- Docker container running successfully
- Prediction endpoint tested successfully

---

## 👨‍💻 Author

**Yash Kumar**

InternSpark Artificial Intelligence Internship