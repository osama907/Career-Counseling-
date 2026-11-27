# Verified Roadmap — AI-Based Career Counseling & Recommendation System

> **What this is.** An updated, codebase-verified roadmap for your FYP, originally mapped against
> **roadmap.sh** tracks (`roadmap.sh/api/v1-official-roadmap/<slug>`, extracted 2026-11-25) and
> **updated on 2026-11-27** to reflect the actual state of the repository (including the Multi-Stage Academic & Career Roadmaps Module).

**Project:** AI-Based Career Counseling and Recommendation System Using NLP and Artificial Neural Networks  
**Stack:** FastAPI · SQLAlchemy · SQLite/PostgreSQL · React 18 + Tailwind + Vite · Keras/TensorFlow · Scikit-learn · NLTK · Docker Compose

---

## 1. The five roadmap.sh tracks that cover this project

| Track | Roadmap URL | Why it applies to your project |
|---|---|---|
| **AI and Data Scientist** | <https://roadmap.sh/ai-data-scientist> | Statistics, EDA, classical ML, deep learning, XAI, MLOps — the academic backbone of Chapters 2–5 of your thesis |
| **AI Engineer** | <https://roadmap.sh/ai-engineer> | The **upgrade path for your chatbot**: LLMs, prompt & context engineering, RAG, vector DBs, agents, MCP, LLM evals, observability, AI safety |
| **Machine Learning** | <https://roadmap.sh/machine-learning> | Model evaluation, NN fundamentals, CNN/RNN/attention, NLP, Explainable AI |
| **MLOps** | <https://roadmap.sh/mlops> | Experiment tracking, model serving, CI/CD, monitoring & observability, IaC, containerization |
| **AI Agents** | <https://roadmap.sh/ai-agents> | Multi-step reasoning for the counseling flow (assessment → gap analysis → learning plan) |

**Supporting tracks** (for the engineering half of the project):

| Track | Roadmap URL |
|---|---|
| Python | <https://roadmap.sh/python> |
| React | <https://roadmap.sh/react> |
| Backend | <https://roadmap.sh/backend> |
| API Design | <https://roadmap.sh/api-design> |
| Docker | <https://roadmap.sh/docker> |
| PostgreSQL | <https://roadmap.sh/postgresql-dba> |
| System Design | <https://roadmap.sh/system-design> |
| Python for Data Analysis | <https://roadmap.sh/python-data-analysis> |
| Data Analyst | <https://roadmap.sh/data-analyst> |
| Git & GitHub | <https://roadmap.sh/git-github> |

---

## 2. Project → roadmap.sh mapping, with verified status

Status legend: ✅ **Built** — verified in codebase · 🟡 **Partial** — implemented in demo/basic form or below production bar · ❌ **Gap** — missing

### Phase 1–2 · Data & Preprocessing
**roadmap.sh track:** AI and Data Scientist → *Exploratory Data Analysis*, *Coding* · Data Analyst · Python for Data Analysis

| roadmap.sh section | Your status |
|---|---|
| EDA — data understanding, analysis & visualization | ✅ `scripts/phase1_eda.py` + `notebooks/` |
| Preprocessing — `ColumnTransformer` pipeline, scalers, stratified splits | ✅ `src/preprocessing/pipeline.py`, `data/processed/*.npy` |
| Learn Python · Data Structures & Algorithms | ✅ Python 3.10–3.14, pandas/scikit-learn |
| Learn SQL | 🟡 SQLAlchemy ORM (`backend/app/db/models.py`, 12 tables) — no raw-SQL/analytics reporting layer |
| Statistics: CLT, Hypothesis Testing, Probability & Sampling | ✅ implied by baselines + ANN evaluation |
| Econometrics (regression, time series) | 🟡 out of scope for a classification FYP — **skip, don't over-build** |

### Phase 3 · Baseline Models
**roadmap.sh track:** AI and Data Scientist → *Machine Learning* · Machine Learning → *Supervised Learning, Classification, Model Evaluation*

| roadmap.sh section | Your status |
|---|---|
| Classic ML (supervised) | ✅ Logistic Regression, Decision Tree, Random Forest (`src/models/baseline_models.py`) |
| Scikit-learn | ✅ `src/models/baseline_models.py` |
| Model Evaluation — Confusion Matrix, F1-Score, ROC-AUC | ✅ reported in `reports/` |
| Validation Techniques (train/val/test, CV) | ✅ stratified splits |

### Phase 4 · The ANN
**roadmap.sh track:** Machine Learning → *Neural Network (NN) Basics, Deep Learning Architectures* · AI and Data Scientist → *Deep Learning*

| roadmap.sh section | Your status |
|---|---|
| NN basics, Deep Learning Libraries (Keras/TensorFlow) | ✅ `src/models/ann_model.py`, `models/saved/ann_career_model.keras` |
| Attention mechanisms, Transformers | 🟡 chatbot is a TF-IDF + Logistic Regression intent classifier, **not** transformer-based |
| Cross-entropy for multi-class, softmax over 34 roles | ✅ 34-class ANN (128-64-32 MLP) |

### Phase 5 · Explainable AI
**roadmap.sh track:** Machine Learning → *Explainable AI* · MLOps → *Explainable AI*

| roadmap.sh section | Your status |
|---|---|
| Permutation feature importance | ✅ `src/explainability/xai.py` |
| SHAP | ✅ SHAP attribution implemented (`GET /api/predictions/{prediction_id}/explanation`) |
| LIME | ❌ **Gap** — roadmap.sh's MLOps track lists both SHAP **and** LIME; add LIME for a second local explanation method |

### Phase 6 · NLP Chatbot  ← **your biggest AI upgrade opportunity**
**roadmap.sh track:** AI Engineer → *Working With LLMs, Prompt Engineering, Context Engineering, Implementing RAG, Vector Databases, Building AI Agents* · AI Agents

| roadmap.sh section | Your status |
|---|---|
| Tokenization / lemmatization / intent classification / entity extraction | ✅ `src/nlp/chatbot.py` (23 intents, 262 patterns, stage & field `EntityExtractor`, structured roadmap cards) |
| **Working With LLMs** (closed + open models, APIs & SDKs) | ❌ **Gap** — no LLM in the loop |
| **Prompt Anatomy / Prompt Engineering** (context, role, constraints, structured output, function calling, temperature, streaming) | ❌ **Gap** |
| **What are Embeddings?** · **Vector Databases** (FAISS, Pinecone, Qdrant, Chroma) | ❌ **Gap** — uses static JSON knowledge bases (`career_knowledge_base.json`, `academic_roadmaps.json`) |
| **Implementing RAG** (chunking → embedding → vector DB → retrieval → generation) | ❌ **Gap** — highest-value academic & technical addition |
| **Building AI Agents** (core components, tools, MCP) | ❌ **Gap** |
| **LLM Evaluations** · **LLM Observability** · **Regression Testing** | ❌ **Gap** |
| **AI Safety & Ethics** (bias & fairness, prompt injection, privacy) | 🟡 disclaimer present, but no quantitative bias/fairness audit on career recommendations |

### Recommendation & Multi-Stage Roadmap Engine
**roadmap.sh track:** AI Engineer → *Context Engineering, Agents* · Data Analyst → *Statistical Analysis*

| roadmap.sh section | Your status |
|---|---|
| Skill-gap analysis → tailored learning roadmap | ✅ `src/recommendation/knowledge_base.py`, `src/recommendation/engine.py` |
| Multi-stage academic & career roadmaps (Matric → Intermediate → BS → Post-BS) | ✅ `src/recommendation/stage_roadmaps.py` (`StageRoadmapGenerator`), `data/external/academic_roadmaps.json` (6 domains, 8 CS tracks, 34 ANN mappings, bridge/eligibility rules) |
| Embedding-based / semantic recommendation systems | 🟡 rule/KB-driven — roadmap.sh lists recommendation systems under embedding use-cases |

### Backend & API
**roadmap.sh track:** Backend · API Design · PostgreSQL · System Design

| roadmap.sh section | Your status |
|---|---|
| REST / JSON APIs, OpenAPI docs | ✅ FastAPI `/docs`, `/health`, 11 endpoint groups including `/api/roadmaps/*` |
| **API Design → Authentication & Authorization, API Keys** | 🟡 **Partial** — `/api/auth/register`, `/api/auth/login`, `/api/auth/profile` exist in `backend/app/main.py` using demo base64 tokens + SHA-256; upgrade to `python-jose` JWT + `bcrypt` and enforce auth/RBAC across protected routes |
| **API Design → API Performance, Rate Limiting, Caching** | ❌ **Gap** |
| **API Design → API Testing, Standards & Compliance, Lifecycle Management (versioning)** | 🟡 automated tests exist (`tests/test_api.py`, `tests/test_roadmaps.py`, `tests/test_nlp.py`, `tests/test_model.py`, `tests/test_pipeline.py`, `tests/test_assessment_submit.py`); no `/api/v1` versioning or formal OpenAPI contract tests |
| **Backend → Relational DBs, Migrations, Connection Pooling** | 🟡 SQLAlchemy ORM + SQLite default / Postgres via Compose, but no Alembic migrations |
| **Backend → Caching, Message Queues, Async** | ❌ **Gap** — sync FastAPI endpoints only |
| **PostgreSQL → Indexes, Query Patterns, Schema Design, Security, Config** | ❌ **Gap** — no explicit index tuning or Postgres production config |
| **System Design → Caching, Idempotency, Rate Limiting, Monitoring** | ❌ **Gap** |

### Frontend
**roadmap.sh track:** React

| roadmap.sh section | Your status |
|---|---|
| Component basics, Vite, Tailwind, Recharts, Multi-view SPA | ✅ React 18 + Tailwind + Vite (`frontend/src/App.jsx` with 10 views including Roadmap Explorer & chatbot roadmap cards) |
| **React Router** | 🟡 `react-router-dom ^7.1.5` is in `frontend/package.json`, but `App.jsx` still uses tab state instead of URL routes |
| **State Management** (Context / Redux / Zustand) | ❌ **Gap** — local component state in `App.jsx` |
| **Forms & validation** (React Hook Form, Zod) | 🟡 Assessment wizard exists with basic input handling, no schema validation |
| **TypeScript** | ❌ **Gap** — plain JSX |
| **Testing** (Vitest, Jest, React Testing Library) | ❌ **Gap** — backend has pytest suite, frontend has none |
| **Performance / Bundle Splitting** | 🟡 Vite build succeeds cleanly, but emits >500 kB chunk warning (`689 kB` JS) |
| Error Boundaries, Suspense | ❌ **Gap** |

### Deployment & Operations
**roadmap.sh track:** MLOps · Docker

| roadmap.sh section | Your status |
|---|---|
| Docker basics, Building Images, Container Registries | 🟡 `docker-compose up --build` locally only |
| **MLOps → Experiment Tracking** (MLflow, DVC) | ❌ **Gap** — no run tracking, metrics not logged to a tracker |
| **MLOps → Model Training & Serving** (batch vs real-time, model registry) | ❌ **Gap** — `.keras` file loaded from disk (`models/saved/`), no model registry |
| **MLOps → CI/CD** (GitLab, GitHub Actions, Jenkins, CML) | ❌ **Gap** — no `.github/workflows/` |
| **MLOps → Monitoring & Observability** (Prometheus, Grafana) | ❌ **Gap** — `/health` exists, no latency/drift/confidence monitoring |
| **MLOps → Data Lineage** | ❌ **Gap** |
| **MLOps → Infrastructure as Code** (Terraform, Ansible) | ❌ **Gap** |
| **MLOps → Cloud Computing** (AWS/Azure/GCP) | ❌ **Gap** — local-only |
| Docker → Container Security, Networking, Deploying Containers | ❌ **Gap** |

### Repo & Workflow
**roadmap.sh track:** Git & GitHub · Python

| roadmap.sh section | Your status |
|---|---|
| Git & GitHub, branching, PRs, issues | ❌ **Gap** — no active git repository initialized in workspace |
| Python → Environments, Package Managers, Config, Testing, Static Typing, Documentation | 🟡 `requirements.txt` + `pytest` exist; no lock file, `pyproject.toml`, `mypy`, or `.env` (uses default secret key) |
| Python → Common Packages (requests, pydantic, sqlalchemy…) | ✅ |
| Python → Concurrency (async/await) | ❌ **Gap** |

---

## 3. The gap, in one line

Your ML pipeline, XAI, Multi-Stage Roadmap Engine, FastAPI backend, and React UI are **solid and thesis-grade**; the parts that roadmap.sh would call **production AI** are the remaining gaps:

```
Built:   Data → Preprocess → Baselines → ANN → SHAP → NLP (23 intents)
         → Multi-Stage Roadmaps (6 domains, 8 CS tracks) → FastAPI → React → Docker
Missing: LLM/RAG chatbot · embeddings & vector DB · LIME · experiment tracking
         model registry & serving · CI/CD · monitoring · real JWT & rate limiting
         caching & async · URL routing/state/frontend tests · cloud deploy
```

---

## 4. Prioritized action plan

### 🔴 P0 — closes the biggest academic gap (2–3 weeks)
1. **Upgrade the chatbot with a RAG pipeline** — <https://roadmap.sh/ai-engineer> → *Implementing RAG*.  
   Embed `data/external/career_knowledge_base.json` and `data/external/academic_roadmaps.json` with a real embedding model, store in **FAISS or Chroma**, retrieve top-k chunks on each user message, and generate grounded answers while preserving your structured roadmap cards.
   - [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1)
   - [Prompt Engineering Guide](https://www.promptingguide.ai/)
   - [RAG for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
   - [Google AI Courses](https://grow.google/ai-coursera)
2. **Add LLM evaluation + bias/fairness checks** — <https://roadmap.sh/ai-engineer> → *LLM Evaluations*, *AI Safety and Ethics*.  
   Build a 50–60 question golden counseling set to measure faithfulness/groundedness, and run fairness checks across gender/stream features on ANN career predictions.
3. **Add LIME** alongside SHAP & permutation importance in `src/explainability/xai.py` — <https://roadmap.sh/mlops> → *Explainable AI*.

### 🟠 P1 — production credibility (2–3 weeks)
4. **Experiment tracking + model registry** — <https://roadmap.sh/mlops> → *Experiment Tracking*, *Model Training & Serving*.  
   Log ANN and baseline training runs (params, metrics, artifacts) with MLflow.
5. **Git + CI/CD** — <https://roadmap.sh/mlops> → *CI/CD*; <https://roadmap.sh/git-github>.  
   Initialize Git, push to GitHub, and add a GitHub Actions workflow running `pytest` + `npm run build` on every push.
6. **Harden Auth & API** — <https://roadmap.sh/api-design> → *Authentication Methods*, *Authorization Methods*, *API Performance*, *Lifecycle Management*.  
   Replace the demo base64/SHA-256 auth in `backend/app/main.py` with `python-jose` JWT + `bcrypt` + `.env` `SECRET_KEY`, add `/api/v1` versioning, and add rate limiting.
7. **Async + caching** — <https://roadmap.sh/backend> → *Caching*, *Asynchronism*; <https://roadmap.sh/system-design> → *Caching*, *Rate Limiting*.

### 🟡 P2 — polish & presentation (1–2 weeks)
8. **Frontend maturity** — <https://roadmap.sh/react> → *Routers*, *State Management*, *Forms*, *Testing*.  
   Wire `react-router-dom` (already installed) to URL routes, add `manualChunks` in `frontend/vite.config.js` to fix the 689 kB bundle warning, and add Vitest + React Testing Library tests.
9. **Database hygiene** — <https://roadmap.sh/postgresql-dba> → *Indexes*, *Schema Design*.  
   Add Alembic migrations and database indexes on foreign keys / frequent queries.
10. **Deploy publicly** — <https://roadmap.sh/docker> → *Deploying Containers*; <https://roadmap.sh/mlops> → *Cloud Computing*.  
    Host backend + frontend + Postgres so examiners can test a live URL.
11. **Monitoring** — <https://roadmap.sh/mlops> → *Monitoring & Observability*.  
    Log prediction latency, confidence distribution, and request counts.

### 🟢 P3 — only if you have time
12. <https://roadmap.sh/ai-agents> → an agentic career counselor that invokes your ANN predictor, skill-gap analyzer, and `StageRoadmapGenerator` as tools/MCP.
13. <https://roadmap.sh/system-design> → full system-design write-up for the thesis architecture chapter.

---

## 5. Resources to work through (links verified on roadmap.sh)

### Core AI/ML — from *AI and Data Scientist* (<https://roadmap.sh/ai-data-scientist>)
| Topic | Resource |
|---|---|
| Mathematics for ML | [Mathematics for Machine Learning](https://imp.i384100.net/baqMYv) |
| Statistics & CLT | [Coursera: Introduction to Statistics](https://imp.i384100.net/3eRv4v) |
| EDA | [EDA with Python and Pandas](https://imp.i384100.net/AWAv4R) · [EDA for Machine Learning](https://imp.i384100.net/GmQMLE) |
| Classical ML | [Open ML Course (ODS)](https://mlcourse.ai/book/topic01/topic01_intro.html) · [Machine Learning Specialization](https://imp.i384100.net/oqGkrg) |
| Theory | [PRML (Bishop)](https://microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) |
| Deep learning | [Deep Learning Specialization](https://imp.i384100.net/Wq9MV3) · [Deep Learning Book](https://www.deeplearningbook.org/) |
| Transformers | [Attention Is All You Need](https://arxiv.org/pdf/1706.03762) · [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) |
| MLOps | [MLOps Specialization](https://imp.i384100.net/nLA5mx) |
| LLM / AI Engineering | [Google AI Courses](https://grow.google/ai-coursera) · [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1) · [Prompt Engineering Guide](https://www.promptingguide.ai/) · [RAG paper](https://arxiv.org/abs/2005.11401) |
| SQL / Python | [SQL Tutorial](https://sqltutorial.org/) · [Google's Python Class](https://developers.google.com/edu/python) · [LeetCode study plans](https://leetcode.com/studyplan/) |
