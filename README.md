# Flask ML Prediction App

A Flask web application that uses a trained Machine Learning model and
StandardScaler to make predictions.

---

## 🚀 Features
- Flask backend
- Pre-trained ML model (`.pkl`)
- StandardScaler integration
- User-friendly web interface

---

## 🧠 Model Details
- Model: Trained using scikit-learn
- Preprocessing: StandardScaler
- Stored as `.pkl` files

---

## 📁 Project Structure
```
first_flask_ml_app/
├── templates/
| └── index.html
├── application.py
├── requirements.txt
├── README.md
├── ridge.pkl
├── scaler.pkl

```

## 🚀 Live Demo
👉 https://firstflaskmlapp-env.eba-4jr4gpm2.eu-north-1.elasticbeanstalk.com


## ☁️ Deployment
- Deployed on AWS Elastic Beanstalk
- EC2 t3.micro (Free Tier)
- Python 3.11, Nginx, Gunicorn
