# ML API Cloud Demo

An end-to-end Machine Learning API built using FastAPI and containerized with Docker.  
This project demonstrates how a trained ML model can be served as a scalable RESTful API and prepared for cloud deployment.

---

## Project Overview

This project implements a machine learning inference service that:

- Loads a pre-trained scikit-learn model
- Exposes prediction endpoints via FastAPI
- Provides automatic interactive API documentation (Swagger UI)
- Is fully containerized using Docker
- Is deployment-ready for platforms like Google Cloud Run

---

## Project Structure
```
ml-api-cloud-demo/
│
├── app/ # FastAPI application
│ └── main.py # API entry point
│
├── train/ # Model training scripts
│ └── train_model.py # Script to train and export model
│
├── Dockerfile # Container configuration
├── requirements.txt # Project dependencies
└── .gitignore
```

---

## How It Works

1. A machine learning model is trained using scikit-learn.
2. The trained model is serialized (pickle/joblib).
3. FastAPI loads the trained model at startup.
4. Clients send JSON data to the `/predict` endpoint.
5. The API returns prediction results.
6. The app is containerized and exposed via Docker.

---

## Tech Stack

- Python
- FastAPI
- Uvicorn
- scikit-learn
- Docker
- REST API architecture

---

## Run Locally (Without Docker)

### 1. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```
### 2.  Install dependencies
```
pip install -r requirements.txt
```

### 3.  Run the API
```
uvicorn app.main:app --reload
```

### Open in browser:
```
http://localhost:8000/docs
```

### Run with Docker
1. Build image
```
docker build -t ml-api-demo .
```
2. Run container
```
docker run -p 8000:8000 ml-api-demo
```

Open:
```
http://localhost:8000/docs
```

Docker Hub

Image available at:
```
docker pull riofalasca/ml-api-demo:latest
```

### Future Improvements
- Add model versioning
- Add logging & monitoring
- Deploy to Google Cloud Run
- Add CI/CD pipeline

### License
This project is built for learning and portfolio purposes.
