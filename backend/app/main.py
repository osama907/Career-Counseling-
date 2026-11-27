

"""
Phase 9: FastAPI Backend
AI-Based Career Counseling and Recommendation System

Endpoints:
  Auth:        POST /api/auth/register, /api/auth/login, GET /api/auth/profile
  Students:    POST/GET/PUT /api/students/profile
  Predictions: POST /api/predictions/recommend, GET /api/predictions/history
  Chat:        POST /api/chat/message, GET /api/chat/history
  Careers:     GET /api/careers, GET /api/careers/{career_id}
  Assessment:  POST /api/assessment/submit, GET /api/assessment/results
  XAI:         GET /api/predictions/{prediction_id}/explanation
  Health:      GET /health

Uses: FastAPI, SQLAlchemy, JWT, Pydantic, bcrypt
"""

import os
import sys
import json
import uuid
import pickle
import datetime
from typing import Optional, List, Any

# ─────────────────────── FASTAPI IMPORTS ──────────────────────
from fastapi import FastAPI, HTTPException, Depends, status, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, EmailStr, Field

# ─────────────────────── PATHS & SYS.PATH ─────────────────────
BASE_DIR  = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('KERAS_HOME', os.path.join(BASE_DIR, 'data'))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
backend_dir = os.path.join(BASE_DIR, 'backend')
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)
MODEL_DIR = os.path.join(BASE_DIR, 'models', 'saved')

# ══════════════════════════════════════════════════════════════
# FASTAPI APP
# ══════════════════════════════════════════════════════════════
app = FastAPI(
    title="AI Career Counseling System API",
    description=(
        "REST API for the AI-Based Career Counseling and Recommendation System. "
        "Combines ANN predictions, NLP chatbot, and explainable AI to guide "
        "students toward suitable IT career paths."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS — allow frontend on localhost during development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

security = HTTPBearer(auto_error=False)

# ══════════════════════════════════════════════════════════════
# IN-MEMORY STORE (replace with PostgreSQL via SQLAlchemy in production)
# ══════════════════════════════════════════════════════════════
_users       = {}   # {user_id: user_dict}
_profiles    = {}   # {user_id: profile_dict}
_predictions = {}   # {user_id: [prediction_dict, ...]}
_chat_hist   = {}   # {user_id: [message_dict, ...]}

# ══════════════════════════════════════════════════════════════
# PYDANTIC SCHEMAS
# ══════════════════════════════════════════════════════════════

class RegisterRequest(BaseModel):
    full_name:  str         = Field(..., min_length=2)
    email:      str         = Field(..., min_length=5)
    password:   str         = Field(..., min_length=6)
    university: Optional[str] = None
    year:       Optional[int] = None


class LoginRequest(BaseModel):
    email:    str
    password: str


class StudentProfileRequest(BaseModel):
    # Academic level: 'matric' | 'fsc' | 'bachelors'
    education_level:      Optional[str] = "bachelors"
    academic_group:       Optional[str] = None
    # Academic percentages
    os_percentage:        float = Field(..., ge=0, le=100, description="Operating Systems %")
    algorithms_pct:       float = Field(..., ge=0, le=100)
    programming_pct:      float = Field(..., ge=0, le=100)
    se_pct:               float = Field(..., ge=0, le=100, description="Software Engineering %")
    networks_pct:         float = Field(..., ge=0, le=100)
    electronics_pct:      float = Field(..., ge=0, le=100)
    architecture_pct:     float = Field(..., ge=0, le=100)
    mathematics_pct:      float = Field(..., ge=0, le=100)
    communication_pct:    float = Field(..., ge=0, le=100)
    # Skills & preferences
    hours_per_day:        float = Field(..., ge=1, le=24)
    logical_quotient:     int   = Field(..., ge=1, le=9)
    hackathons:           int   = Field(..., ge=0, le=10)
    coding_skills:        int   = Field(..., ge=1, le=9)
    public_speaking:      int   = Field(..., ge=1, le=9)
    # Binary fields
    can_work_long:        str   = Field(..., description="yes/no")
    self_learning:        str   = Field(..., description="yes/no")
    extra_courses:        str   = Field(..., description="yes/no")
    certifications:       str
    workshops:            str
    talent_tests:         str   = Field(..., description="yes/no")
    olympiads:            str   = Field(..., description="yes/no")
    reading_writing:      str   = Field(..., description="poor/medium/excellent")
    memory_capability:    str   = Field(..., description="poor/medium/excellent")
    interested_subjects:  str
    job_or_studies:       str   = Field(..., description="job/higherstudies")
    company_type:         str
    senior_inputs:        str   = Field(..., description="yes/no")
    interested_games:     str   = Field(..., description="yes/no")
    book_type:            str
    behaviour:            str   = Field(..., description="gentle/stubborn")
    management_technical: str   = Field(..., description="Management/Technical")
    salary_work:          str   = Field(..., description="salary/work")
    work_style:           str   = Field(..., description="hard worker/smart worker")
    team_work:            str   = Field(..., description="yes/no")
    introvert:            str   = Field(..., description="yes/no")


class AssessmentRequest(BaseModel):
    profile: StudentProfileRequest


class PersonalizedRoadmapRequest(BaseModel):
    current_education_level: str = Field(..., description="matric, intermediate, bachelors, post_bachelors")
    academic_background: Optional[str] = Field("ics", description="ics, fsc_pre_eng, fsc_pre_med, icom, fa, dae, bs_cs, etc.")
    target_domain: Optional[str] = Field(None, description="e.g. computer_science_it, ai_ml, medical_allied_health")
    ann_predicted_role: Optional[str] = Field(None, description="e.g. Software Engineer, Data Architect")
    student_skills: Optional[List[str]] = Field(default_factory=list, description="List of skills user already possesses")


class ChatMessageRequest(BaseModel):
    message:         str  = Field(..., min_length=1, max_length=1000)
    session_id:      Optional[str] = None
    include_profile: bool = True


class TokenResponse(BaseModel):
    access_token: str
    token_type:   str = "bearer"
    user_id:      str
    full_name:    str


# ══════════════════════════════════════════════════════════════
# AUTH UTILITIES (simple JWT-less token for demo)
# ══════════════════════════════════════════════════════════════
import hashlib
import hmac
import base64

SECRET_KEY = os.getenv("SECRET_KEY", "career-counseling-fyp-secret-2024")


def hash_password(password: str) -> str:
    return hashlib.sha256(f"{SECRET_KEY}{password}".encode()).hexdigest()


def create_token(user_id: str) -> str:
    """Simple base64 token for demo. In production, use python-jose JWT."""
    payload = f"{user_id}:{SECRET_KEY}"
    return base64.b64encode(payload.encode()).decode()


def verify_token(token: str) -> Optional[str]:
    """Decode and verify token. Returns user_id or None."""
    try:
        decoded = base64.b64decode(token.encode()).decode()
        user_id, secret = decoded.split(':', 1)
        if secret == SECRET_KEY and user_id in _users:
            return user_id
    except Exception:
        pass
    return None


def get_current_user(creds: Optional[HTTPAuthorizationCredentials] = Depends(security)):
    if creds is None:
        raise HTTPException(status_code=401, detail="Not authenticated")
    user_id = verify_token(creds.credentials)
    if user_id is None:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return _users[user_id]


# ══════════════════════════════════════════════════════════════
# PREDICTION SERVICE (lazy-loaded)
# ══════════════════════════════════════════════════════════════
_ann_model   = None
_preprocessor = None
_label_map   = None


def load_prediction_service():
    global _ann_model, _preprocessor, _label_map
    if _ann_model is not None:
        return True
    try:
        import tensorflow as tf
        import numpy as np

        model_path  = os.path.join(MODEL_DIR, 'ann_career_model.keras')
        preproc_path= os.path.join(MODEL_DIR, 'preprocessor.pkl')
        meta_path   = os.path.join(MODEL_DIR, 'preprocessing_metadata.json')

        if not os.path.exists(model_path):
            return False

        _ann_model = tf.keras.models.load_model(model_path)
        with open(preproc_path, 'rb') as f:
            _preprocessor = pickle.load(f)
        with open(meta_path) as f:
            meta = json.load(f)
        _label_map = meta['label_map']
        return True
    except Exception as e:
        print(f"Model load error: {e}")
        return False


def predict_careers(profile: StudentProfileRequest) -> list:
    """
    Run ANN prediction on student profile.
    Returns top-5 career recommendations with confidence scores.

    IMPORTANT: Confidence scores are model estimates based on training
    data patterns. They are NOT guarantees of career suitability.
    """
    if not load_prediction_service():
        raise HTTPException(503, "Prediction model not available. Run Phase 4 training first.")

    import pandas as pd
    import numpy as np

    # Map profile to dataset column names
    row = {
        'Acedamic percentage in Operating Systems': profile.os_percentage,
        'percentage in Algorithms':                 profile.algorithms_pct,
        'Percentage in Programming Concepts':       profile.programming_pct,
        'Percentage in Software Engineering':       profile.se_pct,
        'Percentage in Computer Networks':          profile.networks_pct,
        'Percentage in Electronics Subjects':       profile.electronics_pct,
        'Percentage in Computer Architecture':      profile.architecture_pct,
        'Percentage in Mathematics':                profile.mathematics_pct,
        'Percentage in Communication skills':       profile.communication_pct,
        'Hours working per day':                    profile.hours_per_day,
        'Logical quotient rating':                  profile.logical_quotient,
        'hackathons':                               profile.hackathons,
        'coding skills rating':                     profile.coding_skills,
        'public speaking points':                   profile.public_speaking,
        'can work long time before system?':        profile.can_work_long,
        'self-learning capability?':                profile.self_learning,
        'Extra-courses did':                        profile.extra_courses,
        'certifications':                           profile.certifications,
        'workshops':                                profile.workshops,
        'talenttests taken?':                       profile.talent_tests,
        'olympiads':                                profile.olympiads,
        'reading and writing skills':               profile.reading_writing,
        'memory capability score':                  profile.memory_capability,
        'Interested subjects':                      profile.interested_subjects,
        'Job/Higher Studies?':                      profile.job_or_studies,
        'Type of company want to settle in?':       profile.company_type,
        'Taken inputs from seniors or elders':      profile.senior_inputs,
        'interested in games':                      profile.interested_games,
        'Interested Type of Books':                 profile.book_type,
        'Gentle or Tuff behaviour?':                profile.behaviour,
        'Management or Technical':                  profile.management_technical,
        'Salary/work':                              profile.salary_work,
        'hard/smart worker':                        profile.work_style,
        'worked in teams ever?':                    profile.team_work,
        'Introvert':                                profile.introvert,
    }

    df  = pd.DataFrame([row])

    # Encode binary and ordinal features matching Phase 2 preprocessing
    binary_yesno_map = {'yes': 1, 'no': 0}
    binary_other_maps = {
        'Job/Higher Studies?':      {'job': 0, 'higherstudies': 1},
        'Gentle or Tuff behaviour?':{'gentle': 0, 'stubborn': 1},
        'Management or Technical':  {'Management': 0, 'Technical': 1},
        'Salary/work':              {'salary': 0, 'work': 1},
        'hard/smart worker':        {'hard worker': 0, 'smart worker': 1},
    }
    yesno_cols = [
        'can work long time before system?', 'self-learning capability?', 'Extra-courses did',
        'talenttests taken?', 'olympiads', 'Taken inputs from seniors or elders',
        'interested in games', 'worked in teams ever?', 'Introvert'
    ]
    for col in yesno_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.lower().map(binary_yesno_map).fillna(0)
    for col, m in binary_other_maps.items():
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().map(m).fillna(0)

    X = _preprocessor.transform(df)
    X = np.asarray(X, dtype=np.float32)

    if hasattr(_ann_model, 'predict'):
        proba = _ann_model.predict(X, verbose=0)[0]
    else:
        proba = _ann_model.predict_proba(X)[0]
    proba = np.asarray(proba, dtype=np.float32)
    top5  = np.argsort(proba)[::-1][:5]

    from recommendation.stage_roadmaps import stage_roadmap_generator
    results = []
    for i, idx in enumerate(top5):
        c_name = _label_map[str(idx)]
        mapping = stage_roadmap_generator.ann_role_mapping.get(c_name, {})
        results.append({
            "rank":        int(i + 1),
            "career":      c_name,
            "confidence":  float(proba[idx]),
            "domain_id":   mapping.get("domain_id", "computer_science_it"),
            "sub_track_id": mapping.get("sub_track_id"),
            "recommended_degree": mapping.get("recommended_degree", "BS Computer Science"),
            "required_intermediate_stream": mapping.get("required_intermediate_stream", "ICS / FSc Pre-Engineering"),
            "key_skills":  mapping.get("key_skills", []),
            "disclaimer":  "Model estimate. Not a guarantee of career suitability."
        })
    return results


def get_level_guidance(profile: StudentProfileRequest) -> dict:
    level = (getattr(profile, 'education_level', None) or "bachelors").lower()
    group = (getattr(profile, 'academic_group', None) or "").strip()

    math = profile.mathematics_pct
    prog = profile.programming_pct
    logic = profile.logical_quotient
    interest = (profile.interested_subjects or "").lower()

    if level == "matric":
        if "program" in interest or "software" in interest or "hack" in interest or prog >= 80:
            rec_stream = "ICS (Computer Science, Mathematics, Physics or Statistics)"
            stream_reason = "Your passion for computing and software makes ICS the premier choice to transition smoothly into BS Computer Science or Software Engineering."
        elif math >= 80 or "engineering" in interest:
            rec_stream = "FSc Pre-Engineering (Mathematics, Physics, Chemistry)"
            stream_reason = "Strong mathematical foundation gives you wide-ranging eligibility for both engineering disciplines and computing universities."
        elif "bio" in group.lower() or "medical" in interest:
            rec_stream = "FSc Pre-Medical (Biology, Physics, Chemistry)"
            stream_reason = "Ideal for medicine, healthcare, biotechnology, and bioinformatics."
        else:
            rec_stream = "ICS (Computer Science) or General Science"
            stream_reason = "Balanced curriculum combining quantitative skills, analytical reasoning, and computer studies."

        return {
            "level": "Matriculation (10th Grade / SSC)",
            "title": "Matric Student College & Stream Guidance",
            "recommended_stream": rec_stream,
            "rationale": stream_reason,
            "top_future_degrees": [
                "BS Computer Science (BSCS)",
                "BS Software Engineering (BSSE)",
                "BS Artificial Intelligence (BSAI)",
                "BS Data Science (BSDS)"
            ],
            "easy_steps": [
                "Target 75%+ marks in 10th Board Exams for merit in top intermediate colleges.",
                "Choose ICS for early coding experience or Pre-Engineering for dual engineering/IT eligibility.",
                "Start learning basic Python or web design (HTML/CSS) during summer breaks.",
                "Develop strong typing skills and foundational computer familiarity."
            ]
        }
    elif level == "fsc":
        if "program" in interest or prog >= 80 or logic >= 7:
            primary_degree = "BS Software Engineering (BSSE) / BS Computer Science (BSCS)"
            degree_reason = "Exceptional analytical and problem-solving aptitude matches top-tier software and systems development."
        elif "network" in interest or "secur" in interest or "cloud" in interest:
            primary_degree = "BS Cybersecurity / Information Security"
            degree_reason = "High alignment with computer networks, systems architecture, and infrastructure defense."
        elif math >= 80:
            primary_degree = "BS Artificial Intelligence (BSAI) / BS Data Science"
            degree_reason = "Advanced mathematics and statistical strengths form the backbone of modern machine learning and data science."
        else:
            primary_degree = "BS Computer Science (BSCS)"
            degree_reason = "Broadest and most versatile foundational degree covering software, web, databases, and algorithms."

        return {
            "level": "FSc / Intermediate (12th Grade / HSSC)",
            "title": "FSc to University Degree Roadmap",
            "recommended_primary_degree": primary_degree,
            "degree_rationale": degree_reason,
            "top_degree_options": [
                {"degree": "BS Software Engineering", "scope": "Application development, mobile apps, enterprise architecture."},
                {"degree": "BS Computer Science", "scope": "Core algorithms, systems programming, AI, theory of computation."},
                {"degree": "BS Artificial Intelligence / Data Science", "scope": "Predictive modeling, machine learning, neural networks, big data."},
                {"degree": "BS Cybersecurity", "scope": "Network defense, digital forensics, ethical hacking, secure coding."}
            ],
            "entrance_test_prep": [
                "Start preparing for university admission tests (ECAT, NTS-NAT-ICS, FAST-NU test, NUST NET).",
                "Master intermediate mathematics: Functions, Limits, Differentiation, Integration, Vectors.",
                "Create a simple starter GitHub repository with 1-2 small projects in Python or C++."
            ]
        }
    else:
        return {
            "level": "Bachelor's (Undergraduate / University)",
            "title": "University to Tech Industry Transition",
            "recommended_focus": "Specialized job role selection based on ANN probability distributions.",
            "action_plan": [
                "Align your final year project (FYP) with your top ANN recommended job role.",
                "Build production-grade GitHub portfolio projects demonstrating end-to-end architecture.",
                "Prepare for technical interviews (Data Structures, Algorithms, System Design)."
            ]
        }


# ══════════════════════════════════════════════════════════════
# CHATBOT SERVICE (lazy-loaded)
# ══════════════════════════════════════════════════════════════
_chatbot = None


def get_chatbot():
    global _chatbot
    if _chatbot is None:
        # Add src to path
        src_dir = os.path.join(BASE_DIR, 'src')
        if src_dir not in sys.path:
            sys.path.insert(0, src_dir)
        try:
            from nlp.chatbot import CareerCounselorBot
            _chatbot = CareerCounselorBot()
        except Exception as e:
            raise HTTPException(503, f"Chatbot service unavailable: {e}")
    return _chatbot


# ══════════════════════════════════════════════════════════════
# ROUTES — HEALTH
# ══════════════════════════════════════════════════════════════
@app.get("/health", tags=["System"])
def health_check():
    """Health check endpoint for Docker and monitoring."""
    model_ready = os.path.exists(os.path.join(MODEL_DIR, 'ann_career_model.keras'))
    return {
        "status":      "healthy",
        "version":     "1.0.0",
        "model_ready": model_ready,
        "timestamp":   datetime.datetime.now(datetime.timezone.utc).isoformat()
    }


# ══════════════════════════════════════════════════════════════
# ROUTES — AUTH
# ══════════════════════════════════════════════════════════════
@app.post("/api/auth/register", response_model=TokenResponse, tags=["Authentication"])
def register(req: RegisterRequest):
    """Register a new student account."""
    # Check duplicate email
    for u in _users.values():
        if u['email'] == req.email:
            raise HTTPException(409, "Email already registered")

    user_id = str(uuid.uuid4())
    _users[user_id] = {
        "user_id":    user_id,
        "full_name":  req.full_name,
        "email":      req.email,
        "password":   hash_password(req.password),
        "university": req.university,
        "year":       req.year,
        "created_at": datetime.datetime.now(datetime.timezone.utc).isoformat()
    }
    token = create_token(user_id)
    return {"access_token": token, "token_type": "bearer",
            "user_id": user_id, "full_name": req.full_name}


@app.post("/api/auth/login", response_model=TokenResponse, tags=["Authentication"])
def login(req: LoginRequest):
    """Login with email and password."""
    for user_id, u in _users.items():
        if u['email'] == req.email and u['password'] == hash_password(req.password):
            token = create_token(user_id)
            return {"access_token": token, "token_type": "bearer",
                    "user_id": user_id, "full_name": u['full_name']}
    raise HTTPException(401, "Invalid email or password")


@app.get("/api/auth/profile", tags=["Authentication"])
def get_auth_profile(user=Depends(get_current_user)):
    """Get current user's auth profile."""
    return {k: v for k, v in user.items() if k != 'password'}


# ══════════════════════════════════════════════════════════════
# ROUTES — STUDENT PROFILE
# ══════════════════════════════════════════════════════════════
@app.post("/api/students/profile", tags=["Student"])
def create_student_profile(profile: StudentProfileRequest,
                            user=Depends(get_current_user)):
    """Save student academic and skills profile."""
    _profiles[user['user_id']] = {
        "user_id":    user['user_id'],
        "profile":    profile.dict(),
        "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat()
    }
    return {"message": "Profile saved successfully"}


@app.get("/api/students/profile", tags=["Student"])
def get_student_profile(user=Depends(get_current_user)):
    """Get student's saved profile."""
    p = _profiles.get(user['user_id'])
    if not p:
        raise HTTPException(404, "Profile not found. Please complete the assessment.")
    return p


@app.put("/api/students/profile", tags=["Student"])
def update_student_profile(profile: StudentProfileRequest,
                             user=Depends(get_current_user)):
    """Update student profile."""
    _profiles[user['user_id']] = {
        "user_id":    user['user_id'],
        "profile":    profile.dict(),
        "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat()
    }
    return {"message": "Profile updated successfully"}


# ══════════════════════════════════════════════════════════════
# ROUTES — PREDICTIONS
# ══════════════════════════════════════════════════════════════
@app.post("/api/predictions/recommend", tags=["Predictions"])
def recommend_careers(user=Depends(get_current_user)):
    """
    Run ANN prediction on student's saved profile.
    Returns top-5 career recommendations.
    """
    p = _profiles.get(user['user_id'])
    if not p:
        raise HTTPException(404, "Complete your profile first.")

    profile = StudentProfileRequest(**p['profile'])
    predictions = predict_careers(profile)
    level_guide = get_level_guidance(profile)

    pred_id = str(uuid.uuid4())
    record  = {
        "prediction_id":   pred_id,
        "user_id":         user['user_id'],
        "education_level": getattr(profile, 'education_level', 'bachelors') or 'bachelors',
        "level_guidance":  level_guide,
        "predictions":     predictions,
        "created_at":      datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "disclaimer":      "These predictions are AI model estimates. They do not guarantee career suitability."
    }

    if user['user_id'] not in _predictions:
        _predictions[user['user_id']] = []
    _predictions[user['user_id']].append(record)

    return record


@app.get("/api/predictions/history", tags=["Predictions"])
def prediction_history(user=Depends(get_current_user)):
    """Get student's prediction history."""
    return _predictions.get(user['user_id'], [])


@app.get("/api/predictions/{prediction_id}/explanation", tags=["Explainability"])
def get_explanation(prediction_id: str, user=Depends(get_current_user)):
    """
    Get XAI explanation for a specific prediction.
    Returns feature contributions for the top predicted career.
    """
    history = _predictions.get(user['user_id'], [])
    pred    = next((p for p in history if p['prediction_id'] == prediction_id), None)
    if not pred:
        raise HTTPException(404, "Prediction not found")

    # In production, run SHAP explainer here
    # For demo, return a structured placeholder explanation
    return {
        "prediction_id":   prediction_id,
        "top_career":      pred['predictions'][0]['career'],
        "explanation_type": "SHAP (feature attribution)",
        "note":            "Run Phase 5 XAI pipeline to generate real SHAP explanations.",
        "disclaimer":      "Feature contributions indicate statistical associations. Not causal factors.",
        "top_features":    [
            {"feature": "coding skills rating",    "effect": "positive", "importance": "high"},
            {"feature": "Programming Concepts %",  "effect": "positive", "importance": "high"},
            {"feature": "hackathons",              "effect": "positive", "importance": "medium"},
            {"feature": "self-learning capability", "effect": "positive", "importance": "medium"},
            {"feature": "Hours working per day",   "effect": "neutral",  "importance": "low"},
        ]
    }


# ══════════════════════════════════════════════════════════════
# ROUTES — CHATBOT
# ══════════════════════════════════════════════════════════════
@app.post("/api/chat/message", tags=["Chatbot"])
def chat_message(req: ChatMessageRequest, user=Depends(get_current_user)):
    """Send a message to the NLP career counseling chatbot."""
    bot = get_chatbot()

    # Get student profile for personalized responses
    student_profile = None
    if req.include_profile:
        p = _profiles.get(user['user_id'])
        if p:
            student_profile = p['profile']

    result = bot.respond(req.message, student_profile)

    msg_record = {
        "message_id":  str(uuid.uuid4()),
        "session_id":  req.session_id or "default",
        "user_id":     user['user_id'],
        "user_message": req.message,
        "bot_response": result['response'],
        "intent":      result['intent'],
        "confidence":  result['confidence'],
        "timestamp":   datetime.datetime.now(datetime.timezone.utc).isoformat()
    }

    if user['user_id'] not in _chat_hist:
        _chat_hist[user['user_id']] = []
    _chat_hist[user['user_id']].append(msg_record)

    return {
        "response":    result['response'],
        "intent":      result['intent'],
        "confidence":  result['confidence'],
        "predictions": result.get('predictions'),
        "entities":    result.get('entities'),
        "message_id":  msg_record['message_id']
    }


@app.get("/api/chat/history", tags=["Chatbot"])
def chat_history(user=Depends(get_current_user)):
    """Get student's chat history."""
    return _chat_hist.get(user['user_id'], [])


# ══════════════════════════════════════════════════════════════
# ROUTES — CAREERS
# ══════════════════════════════════════════════════════════════
# Import knowledge base
try:
    sys.path.insert(0, os.path.join(BASE_DIR, 'src'))
    from recommendation.knowledge_base import CAREER_KNOWLEDGE_BASE, get_career_info
except ImportError:
    CAREER_KNOWLEDGE_BASE = {}
    def get_career_info(name): return {}

TARGET_CLASSES = [
    "Applications Developer", "Business Intelligence Analyst", "Business Systems Analyst",
    "CRM Business Analyst", "CRM Technical Developer", "Data Architect",
    "Database Administrator", "Database Developer", "Database Manager", "Design & UX",
    "E-Commerce Analyst", "Information Security Analyst", "Information Technology Auditor",
    "Information Technology Manager", "Mobile Applications Developer", "Network Engineer",
    "Network Security Administrator", "Network Security Engineer", "Portal Administrator",
    "Programmer Analyst", "Project Manager", "Quality Assurance Associate",
    "Software Developer", "Software Engineer", "Software Quality Assurance (QA) / Testing",
    "Software Systems Engineer", "Solutions Architect", "Systems Analyst",
    "Systems Security Administrator", "Technical Engineer",
    "Technical Services/Help Desk/Tech Support", "Technical Support",
    "UX Designer", "Web Developer"
]


@app.get("/api/careers", tags=["Careers"])
def get_all_careers():
    """List all 34 career categories."""
    careers = []
    for i, name in enumerate(TARGET_CLASSES):
        kb_info = get_career_info(name)
        careers.append({
            "career_id":   i,
            "name":        name,
            "description": kb_info.get("description", "Career information available in knowledge base."),
            "has_details": bool(kb_info)
        })
    return {"careers": careers, "total": len(careers)}


@app.get("/api/careers/{career_id}", tags=["Careers"])
def get_career_detail(career_id: int):
    """Get detailed information about a specific career."""
    if career_id < 0 or career_id >= len(TARGET_CLASSES):
        raise HTTPException(404, "Career not found")
    name    = TARGET_CLASSES[career_id]
    kb_info = get_career_info(name)
    return {
        "career_id": career_id,
        "name":      name,
        "details":   kb_info if kb_info else {"name": name, "note": "Full knowledge base entry in progress."}
    }


# ══════════════════════════════════════════════════════════════
# ROUTES — MULTI-DOMAIN ROADMAPS
# ══════════════════════════════════════════════════════════════
@app.get("/api/domains", tags=["Career Domains"])
def get_domains():
    """List all major academic & career domains (CS, Engineering, Medical, Business, Arts/Design, Law)."""
    try:
        from recommendation.domain_roadmaps import get_all_domains
        return {"domains": get_all_domains()}
    except Exception as e:
        raise HTTPException(500, f"Error loading domains: {e}")


@app.get("/api/domains/{domain_id}", tags=["Career Domains"])
def get_domain_detail(domain_id: str):
    """Get complete step-by-step roadmap and details for a specific domain."""
    try:
        from recommendation.domain_roadmaps import get_domain_by_id
        domain = get_domain_by_id(domain_id)
        if not domain:
            raise HTTPException(404, "Domain not found")
        return domain
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, f"Error loading domain: {e}")


# ══════════════════════════════════════════════════════════════
# ROUTES — MULTI-STAGE ACADEMIC & CAREER ROADMAPS
# ══════════════════════════════════════════════════════════════
@app.get("/api/roadmaps/domains", tags=["Roadmaps"])
def get_roadmap_domains():
    """
    Returns all 6 major academic domains and their 8 CS specialization sub-tracks
    with verified authority metadata.
    """
    from recommendation.stage_roadmaps import stage_roadmap_generator
    return stage_roadmap_generator.get_all_domains()


@app.get("/api/roadmaps/{domain_id}", tags=["Roadmaps"])
def get_multi_stage_domain_roadmap(
    domain_id: str,
    stage: Optional[str] = Query(None, description="matric, intermediate, bachelors, post_bachelors"),
    sub_track: Optional[str] = Query(None, description="CS sub-track id e.g. ai_ml, fullstack_web, cybersecurity")
):
    """
    Returns the complete 4-stage progressive roadmap for a domain or CS sub-track,
    optionally filtered to a specific stage.
    """
    from recommendation.stage_roadmaps import stage_roadmap_generator
    stage_val = stage if isinstance(stage, str) else None
    sub_track_val = sub_track if isinstance(sub_track, str) else None
    detail = stage_roadmap_generator.get_domain_detail(domain_id=domain_id, sub_track_id=sub_track_val, stage=stage_val)
    if not detail:
        raise HTTPException(404, f"Domain '{domain_id}' not found.")
    return detail


@app.post("/api/roadmaps/personalized", tags=["Roadmaps"])
def get_personalized_roadmap(req: PersonalizedRoadmapRequest):
    """
    Generates a personalized step-by-step roadmap starting from the student's current stage forward,
    injecting HEC/PEC bridge rules, entrance test guidance, and skill-gap analysis.
    """
    from recommendation.stage_roadmaps import stage_roadmap_generator
    return stage_roadmap_generator.generate_personalized_roadmap(
        current_education_level=req.current_education_level,
        academic_background=req.academic_background,
        target_domain=req.target_domain,
        ann_predicted_role=req.ann_predicted_role,
        student_skills=req.student_skills
    )


# ══════════════════════════════════════════════════════════════
# ROUTES — ASSESSMENT
# ══════════════════════════════════════════════════════════════
@app.post("/api/assessment/submit", tags=["Assessment"])
def submit_assessment(req: AssessmentRequest, user=Depends(get_current_user)):
    """
    Submit student assessment, save profile, and return predictions.
    Single endpoint that covers profile saving + prediction.
    """
    # Save profile
    _profiles[user['user_id']] = {
        "user_id":    user['user_id'],
        "profile":    req.profile.dict(),
        "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat()
    }

    # Get predictions
    try:
        predictions = predict_careers(req.profile)
    except HTTPException:
        predictions = None

    pred_record = None
    if predictions:
        pred_id = str(uuid.uuid4())
        level_guide = get_level_guidance(req.profile)
        pred_record = {
            "prediction_id":   pred_id,
            "user_id":         user['user_id'],
            "education_level": getattr(req.profile, 'education_level', 'bachelors') or 'bachelors',
            "level_guidance":  level_guide,
            "predictions":     predictions,
            "created_at":      datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "disclaimer":      "AI model estimates. Not guarantees of career suitability."
        }
        if user['user_id'] not in _predictions:
            _predictions[user['user_id']] = []
        _predictions[user['user_id']].append(pred_record)

    return {
        "message":    "Assessment submitted successfully",
        "profile_saved": True,
        "predictions":   pred_record
    }


@app.get("/api/assessment/results", tags=["Assessment"])
def get_assessment_results(user=Depends(get_current_user)):
    """Get student's latest assessment results."""
    history = _predictions.get(user['user_id'], [])
    if not history:
        raise HTTPException(404, "No assessment results found. Submit assessment first.")
    return history[-1]


# ══════════════════════════════════════════════════════════════
# ENTRY POINT
# ══════════════════════════════════════════════════════════════
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        reload_dirs=[str(BASE_DIR)]
    )

