# System Architectural & UML Diagrams
## AI-Based Career Counseling and Recommendation System

---

### 1. System Architecture Diagram

```mermaid
flowchart TD
    subgraph ClientLayer ["Client Layer (Frontend)"]
        UI["React.js + Tailwind CSS SPA"]
        Dashboard["Student Dashboard"]
        AssessmentUI["Assessment Form"]
        ChatUI["Conversational NLP Chatbot"]
        ExplorerUI["34 Careers Explorer"]
    end

    subgraph APILayer ["API & Business Logic (FastAPI)"]
        Router["FastAPI Gateway (/api)"]
        AuthModule["JWT Authentication"]
        PredictionModule["Prediction Service"]
        ChatbotModule["NLP Chat Engine"]
        RecommendationModule["Personalized Recommendation Engine"]
        XAIModule["Explainability Service"]
    end

    subgraph AIEngine ["AI & ML Core (Python / TensorFlow / Scikit-Learn)"]
        Pipeline["Fitted Preprocessing ColumnTransformer"]
        ANN["Trained ANN Classifier (128-64-32 Softmax)"]
        NLP["NLTK Preprocessing & TF-IDF Vectorizer"]
        IntentCLF["Multinomial Intent Classifier"]
        XAI["Permutation / SHAP Attribution"]
    end

    subgraph DataLayer ["Data & Storage Layer"]
        DB[("PostgreSQL / SQLite Database")]
        KB[("Career Knowledge Base (JSON)")]
        ModelsStorage[("Serialized Models & Metadata (.keras, .pkl)")]
    end

    UI --> Router
    Dashboard --> Router
    AssessmentUI --> Router
    ChatUI --> Router
    ExplorerUI --> Router

    Router --> AuthModule
    Router --> PredictionModule
    Router --> ChatbotModule
    Router --> RecommendationModule
    Router --> XAIModule

    PredictionModule --> Pipeline
    Pipeline --> ANN
    ChatbotModule --> NLP
    NLP --> IntentCLF
    XAIModule --> XAI

    AuthModule --> DB
    RecommendationModule --> KB
    PredictionModule --> ModelsStorage
```

---

### 2. Entity-Relationship (ER) Diagram

```mermaid
erDiagram
    USERS ||--o| STUDENT_PROFILES : "has"
    USERS ||--o{ ASSESSMENTS : "submits"
    USERS ||--o{ PREDICTIONS : "receives"
    USERS ||--o{ CHAT_SESSIONS : "initiates"

    STUDENT_PROFILES ||--o| ACADEMIC_RECORDS : "contains"
    STUDENT_PROFILES ||--o{ STUDENT_SKILLS : "possesses"
    STUDENT_PROFILES ||--o{ STUDENT_INTERESTS : "indicates"

    PREDICTIONS ||--o| PREDICTION_EXPLANATIONS : "explained_by"
    CAREER_CATEGORIES ||--o{ CAREER_ROADMAPS : "defines"
    CHAT_SESSIONS ||--o{ CHAT_MESSAGES : "contains"

    USERS {
        string user_id PK
        string email
        string password_hash
        string full_name
        string university
        int academic_year
        datetime created_at
    }

    STUDENT_PROFILES {
        int id PK
        string user_id FK
        float hours_per_day
        int logical_quotient
        int hackathons
        int coding_skills
        int public_speaking
        boolean can_work_long
        boolean self_learning
        string management_technical
    }

    ACADEMIC_RECORDS {
        int id PK
        int profile_id FK
        float os_pct
        float algorithms_pct
        float programming_pct
        float se_pct
        float networks_pct
        float math_pct
    }

    CAREER_CATEGORIES {
        int id PK
        int career_code
        string career_name
        string category_cluster
        text description
    }

    PREDICTIONS {
        int id PK
        string prediction_id PK
        string user_id FK
        string top_career
        float top_score
        json top5_results
        datetime created_at
    }

    CHAT_MESSAGES {
        int id PK
        string session_id FK
        text user_message
        text bot_response
        string intent
        float confidence
        datetime timestamp
    }
```

---

### 3. Use-Case Diagram

```mermaid
flowchart LR
    Student((Student))
    Admin((Academic Admin))

    subgraph System ["AI Career Counseling System"]
        UC1["Register / Authenticate"]
        UC2["Submit Academic & Technical Assessment"]
        UC3["View ANN Top-5 Career Matches"]
        UC4["Inspect Explainable AI (XAI) Attribution"]
        UC5["Chat with NLP Career Counselor"]
        UC6["Explore 34 Career Roadmaps"]
        UC7["Perform Skill Gap Analysis"]
        UC8["Manage Dataset & Retrain Models"]
    end

    Student --> UC1
    Student --> UC2
    Student --> UC3
    Student --> UC4
    Student --> UC5
    Student --> UC6
    Student --> UC7

    Admin --> UC1
    Admin --> UC8
    Admin --> UC6
```

---

### 4. Activity Diagram: Student Assessment to Recommendation

```mermaid
flowchart TD
    Start([Start]) --> Login[Student Logs into Platform]
    Login --> Assessment[Fill Academic Percentages & Technical Ratings]
    Assessment --> Validate{Data Valid?}
    Validate -- No --> Error[Prompt Missing/Invalid Fields] --> Assessment
    Validate -- Yes --> Submit[Submit Assessment to FastAPI Gateway]
    Submit --> Transform[ColumnTransformer Normalizes & Encodes 98 Features]
    Transform --> ANNInference[ANN Computes Softmax Probability Across 34 Classes]
    ANNInference --> Top5[Extract Top 5 Career Roles with Scores]
    Top5 --> XAICompute[Generate Feature Importance Attribution]
    XAICompute --> RecEngine[Recommendation Engine Builds Gap Analysis & Roadmaps]
    RecEngine --> SaveDB[(Store Predictions in Database)]
    SaveDB --> Display[Display Results on Student Dashboard]
    Display --> End([End])
```

---

### 5. Sequence Diagram: NLP Conversational Interaction

```mermaid
sequenceDiagram
    autonumber
    actor Student
    participant UI as Chatbot Interface (React)
    participant API as FastAPI /api/chat/message
    participant NLP as NLP Pipeline (NLTK)
    participant CLF as Intent Classifier (Logistic Regression)
    participant ANN as ANN Prediction Service
    participant DB as SQLite / PostgreSQL

    Student->>UI: Types "Which career is suitable for me?"
    UI->>API: POST /api/chat/message (user_id, message)
    API->>NLP: Tokenize, Lemmatize, Remove Stopwords
    NLP->>CLF: Predict Intent from Normalized Vector
    CLF-->>API: Intent: "career_recommendation", Confidence: 66.8%
    
    opt If personalized profile exists
        API->>ANN: Fetch Stored Profile & Run Top-5 Inference
        ANN-->>API: Top 5 Predicted Roles with Scores
    end

    API->>DB: Save Chat Message & Intent Log
    API-->>UI: Return Formatted Counseling Guidance & Recommendation Cards
    UI-->>Student: Display Chatbot Response & Follow-up Options
```

---

### 6. Data Flow Diagram (DFD Level 1)

```mermaid
flowchart LR
    Student[Student User]
    P1[1.0 Authentication & Profile Management]
    P2[2.0 Assessment & Preprocessing Pipeline]
    P3[3.0 ANN Inference & XAI Engine]
    P4[4.0 NLP Chatbot Processing]
    P5[5.0 Knowledge & Roadmap Retrieval]

    D1[(Users & Profiles DB)]
    D2[(Predictions & Explanations DB)]
    D3[(Career Knowledge Base)]
    D4[(Chat Logs DB)]

    Student -->|Credentials| P1
    P1 -->|Store Profile| D1

    Student -->|Assessment Answers| P2
    P2 -->|Transformed Vectors| P3
    P3 -->|Top 5 & Attributions| D2
    D2 -->|Dossier| Student

    Student -->|Natural Language Inquiry| P4
    P4 -->|Context & Intent| D4
    P4 -->|Career Inquiries| P5
    P5 -->|Roadmaps & Skills| D3
    P5 -->|Guidance Response| Student
```

