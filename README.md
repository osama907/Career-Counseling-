# AI-Based Career Counseling and Recommendation System Using NLP and Artificial Neural Networks

## Computer Science Final Year Project (FYP)

An enterprise-grade, academic final year project combining:
1. **Artificial Neural Networks (ANN)** for multi-class career classification across 34 target roles.
2. **Natural Language Processing (NLP)** for an intelligent career counseling conversational agent.
3. **Machine Learning Baselines** (Logistic Regression, Decision Trees, Random Forests) for comparative validation.
4. **Explainable AI (XAI)** through permutation feature importance and SHAP attribution.
5. **Personalized Recommendation Engine** with skill gap analysis and tailored learning roadmaps.
6. **Full-Stack Web Architecture** with FastAPI backend, SQLAlchemy ORM, and React 18 + Tailwind CSS frontend.

---

## 🚀 Quick Start on Windows

### Prerequisites
- Python 3.10+ (Tested up to Python 3.14)
- Node.js 18+ and npm
- Git

### 1. Clone & Set Up Backend
```powershell
# Navigate to project root
cd c:\Users\Lenovo\OneDrive\Desktop\career-Counseling

# (Optional) Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install Python requirements
pip install -r requirements.txt
```

### 2. Run Preprocessing & Model Training (If needed)
The dataset (`data/raw/career_pred.csv`) contains 20,000 student records.
```powershell
# Run Phase 1 Exploratory Data Analysis
python scripts/phase1_eda.py

# Run Phase 2 Preprocessing Pipeline
python src/preprocessing/pipeline.py

# Run Phase 3 Baseline Models
python src/models/baseline_models.py

# Run Phase 4 ANN Model Training
python src/models/ann_model.py

# Run Phase 5 Explainable AI
python src/explainability/xai.py

# Run Phase 6 NLP Chatbot Intent Classifier
python src/nlp/chatbot.py
```

### 3. Start the Backend API Server
```powershell
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
```
- Swagger Interactive Documentation: `http://localhost:8000/docs`
- Health Check: `http://localhost:8000/health`

### 4. Start the React Frontend
Open a new PowerShell terminal:
```powershell
cd c:\Users\Lenovo\OneDrive\Desktop\career-Counseling\frontend
npm install
npm run dev
```
Open your browser at `http://localhost:5173`.

---

## 🐳 Docker Deployment
To run the full stack (FastAPI Backend + React Frontend + PostgreSQL Database) with Docker Compose:
```powershell
docker-compose up --build -d
```
- Frontend: `http://localhost`
- Backend API: `http://localhost:8000/docs`

---

## 🧪 Running Automated Tests
```powershell
python tests/test_pipeline.py
python tests/test_model.py
python tests/test_nlp.py
python tests/test_api.py
```

---

## 📁 Repository Structure
```
├── backend/                  # FastAPI REST API & SQLAlchemy ORM
│   ├── app/
│   │   ├── db/              # Models, Session, SQLite/PostgreSQL
│   │   └── main.py          # Complete API Endpoints
├── config/                   # Preprocessing & Dataset Configurations
├── data/
│   ├── raw/                 # Original untouched dataset (career_pred.csv)
│   ├── processed/           # Stratified train/val/test splits (.npy)
│   └── external/            # 34 Career Knowledge Base JSON
├── docs/                     # Academic Thesis Chapters (1-6) & Diagrams
├── frontend/                 # React.js, Tailwind CSS, Recharts, Vite
│   ├── src/                 # Dashboard, Assessment, Chatbot, Explorer
├── models/
│   └── saved/               # Trained ANN (.keras/.pkl), Scalers, Metadata
├── notebooks/                # Jupyter EDA Notebook
├── reports/                  # Markdown Reports, Statistics, Figures
├── scripts/                  # Automation scripts
├── src/                      # AI Research & Engineering Code
│   ├── explainability/      # XAI and Permutation/SHAP
│   ├── models/              # ANN Architecture & Baseline Classifiers
│   ├── nlp/                 # Tokenization, Lemmatization, Chatbot
│   ├── preprocessing/       # ColumnTransformer Pipeline
│   └── recommendation/      # Knowledge Base & Recommendation Engine
└── tests/                    # Unit & Integration Tests
```

---

## ⚖️ Academic Integrity & Disclaimer
- Target class predictions are statistical model estimates, not guarantees of employment or professional suitability.
- Predictions should be utilized as guidance in collaboration with certified educational mentors.

