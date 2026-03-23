# 🧬 Blood Cancer AI – AI-Powered Diagnosis Dashboard

![Blood Cancer AI](./frontend/src/assets/hero.jpg)

An end-to-end **AI-powered web application** for **blood cancer detection** using microscopic blood images.  
This system combines **Convolutional Neural Networks (CNN)** for feature extraction and **XGBoost** for prediction, delivering **accurate and instant diagnosis** through a modern React dashboard.

---

## 🚀 Features

- **AI Diagnosis**: Upload blood cell images and get instant prediction results.
- **Prediction Confidence**: Visualized with progress bars for transparency.
- **Medical Insights**: Understand results with curated insights for each stage.
- **Ensemble Model**: CNN + XGBoost for robust prediction.
- **Responsive UI**: Built with React + Vite for smooth experience on desktop and mobile.
- **Dockerized**: Easy deployment with `docker-compose`.

---

## 🗂 Project Structure

```text
blood_cancer_ai/
│
├── backend/                         # 🔥 FastAPI + AI Backend
│   ├── api/app.py                   # FastAPI entrypoint
│   ├── src/                         # AI logic & helpers
│   ├── models/                      # Saved models (CNN/XGBoost)
│   ├── config/                      # Config files
│   ├── temp/                        # Uploaded images
│   ├── train_pipeline.py            # Main training script
│   └── requirements.txt
│
├── frontend/                        # ⚛️ React + Vite Dashboard
│   ├── src/
│   │   ├── components/              # Reusable components (Navbar, UploadCard, Loader, etc.)
│   │   ├── pages/                   # Home & Dashboard pages
│   │   ├── assets/                  # Images for hero/insights
│   │   ├── services/api.js          # Backend API integration
│   │   └── styles.css
│   ├── package.json
│   └── vite.config.js
│
├── data/                            # Dataset (ignored in git)
├── saved_features/                  # Optional optimization
├── notebooks/                       # Experiments & research
├── .gitignore
├── docker-compose.yml
└── README.md

### Installation

1. Clone repo: `git clone <repo-url>`
2. Backend: `cd backend && pip install -r requirements.txt && uvicorn api.app:app --reload`
3. Frontend: `cd frontend && npm install && npm run dev`
4. Docker: `docker-compose up --build`


## ⚙️ Tech Stack
- Frontend: React, Vite, CSS, Axios
- Backend: Python, FastAPI, Uvicorn
- AI Models: CNN (PyTorch/TensorFlow), XGBoost
- Deployment: Docker, docker-compose

## 👨‍💻 Author
Your Name – [GitHub](https://github.com/yourusername) | [LinkedIn](https://linkedin.com/in/yourprofile)