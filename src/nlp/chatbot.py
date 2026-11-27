"""
Phase 6: NLP Chatbot for Career Counseling
AI-Based Career Counseling and Recommendation System

Pipeline:
  1. Text Normalization
  2. Tokenization
  3. Lemmatization
  4. TF-IDF Vectorization
  5. Intent Classification (Logistic Regression)
  6. Entity Extraction
  7. Context Management
  8. Response Generation (integrated with ANN prediction service)

Uses: NLTK, scikit-learn, re
"""

import re
import os
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
import json
import pickle
import random
import string
from typing import Optional

# ─────────────────────────── PATHS ───────────────────────────
BASE_DIR  = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_DIR = os.path.join(BASE_DIR, 'models', 'saved')
NLP_DIR   = os.path.join(BASE_DIR, 'src',    'nlp')

# ═══════════════════════════════════════════════════════════════
# INTENT DATASET
# ═══════════════════════════════════════════════════════════════
INTENTS = {
    "greeting": {
        "patterns": [
            "hello", "hi", "hey", "good morning", "good afternoon", "good evening",
            "hi there", "howdy", "what's up", "greetings", "hiya", "hey there",
            "how are you", "how are you doing", "how do you do"
        ],
        "responses": [
            "Hello! 👋 I'm your AI Career Counselor. How can I help you today?",
            "Hi there! Welcome to the Career Counseling System. What can I assist you with?",
            "Hey! Ready to explore career options? Ask me anything about careers in tech! 🚀",
        ]
    },
    "career_recommendation": {
        "patterns": [
            "which career is suitable for me",
            "what career should i choose",
            "recommend me a career",
            "suggest a career",
            "what job is right for me",
            "career recommendation",
            "best career for me",
            "which field should i go into",
            "what should i become",
            "career advice",
            "i need career guidance",
            "i don't know what career to choose",
            "help me choose a career",
            "what is my best career option",
            "which profession suits me"
        ],
        "responses": [
            "To give you a personalized recommendation, I need to analyze your profile! "
            "Please complete the academic assessment if you haven't already. "
            "Once done, I can predict your top career matches using our AI model. 🎯",
            "Great question! Our AI system can recommend careers based on your academic "
            "performance, skills, and interests. Have you filled in your assessment yet?",
        ],
        "needs_profile": True
    },
    "academic_guidance": {
        "patterns": [
            "which subjects should i study",
            "what subjects are important",
            "academic guidance",
            "what should i focus on in university",
            "how important is mathematics",
            "should i study programming",
            "what courses matter",
            "academic performance",
            "how to improve grades",
            "study tips for computer science",
            "what to study for software engineering",
            "important subjects for it",
        ],
        "responses": [
            "For a strong IT career foundation, focus on: **Mathematics** (algorithms, ML), "
            "**Programming** (Python, Java, C++), **Data Structures**, **Computer Networks**, "
            "and **Software Engineering** principles. 📚",
            "Academic performance in core CS subjects strongly influences career paths. "
            "High performance in Algorithms and Programming Concepts aligns with Software Engineering roles. "
            "Excellence in Networking subjects aligns with Network/Security roles.",
        ]
    },
    "skill_development": {
        "patterns": [
            "what skills do i need",
            "how to improve my technical skills",
            "skills for software engineer",
            "skills to become a developer",
            "what skills are needed",
            "how to become better programmer",
            "technical skills",
            "soft skills for it",
            "what should i learn",
            "how can i improve myself",
            "what skills to develop",
            "coding skills",
            "communication skills for it",
            "i am good at mathematics and programming what should i choose",
        ],
        "responses": [
            "Key technical skills for IT careers: **Python**, **Data Structures & Algorithms**, "
            "**SQL & Databases**, **Git/Version Control**, **Cloud platforms** (AWS/Azure/GCP), "
            "and **Cybersecurity basics**. 💻",
            "If you're strong in Mathematics and Programming, careers in **Software Engineering**, "
            "**Data Science**, **AI/ML Engineering**, or **Systems Architecture** are great fits! "
            "Consider building projects on GitHub to demonstrate your skills.",
        ]
    },
    "career_comparison": {
        "patterns": [
            "difference between data scientist and ai engineer",
            "software developer vs software engineer",
            "what is the difference between",
            "compare careers",
            "data analyst vs data scientist",
            "frontend vs backend developer",
            "network engineer vs security engineer",
            "web developer vs software engineer",
            "which is better",
            "career comparison",
        ],
        "responses": [
            "Great question! Here's a quick comparison:\n\n"
            "**Data Scientist**: Focuses on extracting insights from data using statistics and ML.\n"
            "**AI Engineer**: Builds and deploys AI/ML systems at scale in production.\n\n"
            "Both require strong math/programming skills, but AI Engineers focus more on MLOps and system design.",
            "**Software Developer** typically builds specific applications/features. "
            "**Software Engineer** implies a broader role including system design, architecture, and engineering principles. "
            "In practice, the titles are often used interchangeably in industry.",
        ]
    },
    "university_guidance": {
        "patterns": [
            "which university should i choose",
            "best university for computer science",
            "online courses university",
            "higher studies",
            "masters degree",
            "phd in computer science",
            "university admission",
            "study abroad",
            "university ranking",
        ],
        "responses": [
            "For higher studies in Computer Science, consider top global programs. However, "
            "I cannot provide specific admission requirements or rankings as these change annually. "
            "Please refer to official university websites for accurate, up-to-date information. 🎓",
            "Whether to pursue a job or higher studies depends on your goals. "
            "Higher studies are valuable for research roles, academia, or specialized fields like AI/ML. "
            "Industry experience through internships is equally valuable for practical roles.",
        ]
    },
    "job_opportunities": {
        "patterns": [
            "what jobs are available",
            "job market",
            "job opportunities in it",
            "is software engineering in demand",
            "career prospects",
            "employment rate",
            "getting a job",
            "job search tips",
            "how to find a job",
            "internship",
            "fresher jobs",
        ],
        "responses": [
            "The IT job market is broad and growing. Hot areas include: **Cloud Computing**, "
            "**Cybersecurity**, **AI/ML**, **Data Engineering**, and **Full-Stack Development**. "
            "Note: I cannot provide specific salary statistics or employment rates as these vary by region and time. 📊",
            "To improve job prospects: build a strong **GitHub portfolio**, earn relevant **certifications** "
            "(AWS, Google, Microsoft), participate in **hackathons**, and develop strong **communication skills**.",
        ]
    },
    "course_recommendations": {
        "patterns": [
            "what courses should i study",
            "online courses",
            "certifications to get",
            "udemy coursera",
            "free courses",
            "learning resources",
            "where to learn programming",
            "how to learn machine learning",
            "how to learn cybersecurity",
            "best certifications",
            "aws certification",
            "google certification",
            "courses for data science",
        ],
        "responses": [
            "Recommended learning paths:\n"
            "• **Python**: Python.org, freeCodeCamp, Codecademy\n"
            "• **Data Science/ML**: Coursera (Andrew Ng's ML Course), fast.ai\n"
            "• **Cybersecurity**: CompTIA Security+, Cybrary, TryHackMe\n"
            "• **Cloud**: AWS Free Tier, Google Cloud Skills Boost\n"
            "• **Web Dev**: The Odin Project, freeCodeCamp\n"
            "These are general recommendations. Always verify course content is current. 📖",
        ]
    },
    "career_roadmap": {
        "patterns": [
            "how to become a software engineer",
            "how to become an ai engineer",
            "career roadmap",
            "roadmap for data scientist",
            "how to become a web developer",
            "career path",
            "steps to become",
            "how to start a career in",
            "beginner to advanced",
            "learning path",
        ],
        "responses": [
            "**Software Engineer Roadmap** (Beginner -> Advanced):\n"
            "1️⃣ Learn a language (Python/Java/C++)\n"
            "2️⃣ Data Structures & Algorithms\n"
            "3️⃣ Build projects (GitHub)\n"
            "4️⃣ Learn Git, Databases, APIs\n"
            "5️⃣ System Design basics\n"
            "6️⃣ Contribute to open source\n"
            "7️⃣ Internship/entry-level position\n\n"
            "For a specific career roadmap, tell me which career you're interested in!",
        ]
    },
    "career_information": {
        "patterns": [
            "tell me about software engineer",
            "what does a data scientist do",
            "what is a network engineer",
            "career information",
            "job description",
            "what do they do",
            "responsibilities of",
            "what is the role of",
            "explain the career",
            "what is cybersecurity",
            "what is data architecture",
            "what is ux design",
        ],
        "responses": [
            "I have a knowledge base covering all 34 career categories in our system. "
            "Which specific career would you like to know about? Just name it and I'll explain "
            "their role, responsibilities, required skills, and learning roadmap! 🗂️",
        ]
    },
    "weakness_assessment": {
        "patterns": [
            "what are my weaknesses",
            "where am i weak",
            "how can i improve",
            "skill gaps",
            "what skills am i missing",
            "my weak areas",
            "areas of improvement",
            "what do i need to learn",
        ],
        "responses": [
            "To assess your weaknesses and skill gaps, I need to analyze your profile! "
            "Please complete the assessment, and I'll generate a personalized **Skill Gap Analysis** "
            "showing which areas you should focus on to reach your target career. 📈",
        ],
        "needs_profile": True
    },
    "matric_guidance": {
        "patterns": [
            "matric", "matric student", "after matric", "after 10th", "10th class",
            "which field after matric", "ics or pre engineering", "should i do ics or pre engineering",
            "guidance for matric student", "career options for 10th class",
            "which group is best in fsc", "is ics good for software engineering",
            "can i do software engineering after fsc pre medical", "what to do after 10th"
        ],
        "responses": [
            "**Guidance for Matric Students (10th Class)**:\n\n"
            "1️⃣ **ICS (Computer Science, Math, Physics/Stats)**: Best if your goal is software engineering, web development, or AI. Gives you a head start in programming!\n"
            "2️⃣ **FSc Pre-Engineering**: Best for flexibility. You can apply to both Engineering (Electrical/Mechanical) and all Computing/IT degrees.\n"
            "3️⃣ **FSc Pre-Medical**: Best for healthcare and medical fields (and most universities now also accept Pre-Med students into BS Computer Science with a basic math bridge course!).\n\n"
            "💡 **Next Step**: Select **Matric Student** in our Assessment Wizard to get a personalized recommendation based on your marks and interests!",
        ]
    },
    "fsc_guidance": {
        "patterns": [
            "fsc", "fsc student", "intermediate", "after fsc", "after 12th", "12th class",
            "which degree after fsc", "which degree after ics", "fsc pre engineering careers",
            "what should i do after fsc", "best bs computer science university",
            "fsc career advice", "bs cs vs bs se", "bs software engineering vs computer science"
        ],
        "responses": [
            "**Guidance for FSc / Intermediate Students**:\n\n"
            "• **Top Computing Degrees**: BS Software Engineering (BSSE), BS Computer Science (BSCS), BS Artificial Intelligence (BSAI), and BS Cybersecurity.\n"
            "• **Entry Test Focus**: Master Intermediate Mathematics (Calculus, Algebra, Trigonometry) for entry tests like ECAT, NUST NET, FAST-NU, and NTS-NAT.\n"
            "• **Skills to start now**: Learn Python basics and build small starter projects on GitHub.\n\n"
            "💡 **Next Step**: Choose **FSc Student** in our Assessment Wizard to discover which BS degree and tech career matches your academic strengths best!",
        ]
    },
    "engineering_roadmap": {
        "patterns": [
            "engineering roadmap", "how to become an engineer", "mechanical engineering roadmap",
            "electrical engineering roadmap", "how to become electrical engineer",
            "how to become mechanical engineer", "civil engineering careers", "mechatronics roadmap",
            "engineering entry test ecat", "ecat preparation"
        ],
        "responses": [
            "⚙️ **Engineering & Technology Roadmap**:\n\n"
            "1️⃣ **Matric (10th)**: Science group with >80% in Mathematics and Physics.\n"
            "2️⃣ **FSc (11th-12th)**: FSc Pre-Engineering (Math, Physics, Chemistry). Master Calculus & Electromagnetism; prepare for ECAT / NUST-NET / GIKI tests.\n"
            "3️⃣ **Bachelor's (PEC Accredited BE/BS)**: Choose Electrical, Mechanical, Mechatronics, or Civil. Master CAD (SolidWorks/AutoCAD), MATLAB, and industrial prototypes.\n"
            "4️⃣ **Professional**: Register with Pakistan Engineering Council (PEC) as a Registered Engineer (RE); target industry roles in automation, power grids, or manufacturing!\n\n"
            "Explore our full Engineering Roadmap in the **Career Domains** section!",
        ]
    },
    "medical_roadmap": {
        "patterns": [
            "medical roadmap", "how to become a doctor", "mbbs roadmap", "mdcat preparation",
            "careers after fsc pre medical", "pharm-d roadmap", "biotechnology roadmap",
            "dpt career path", "bds roadmap", "dentist career path"
        ],
        "responses": [
            "🩺 **Medical & Health Sciences Roadmap**:\n\n"
            "1️⃣ **Matric (10th)**: Science with Biology (>85% marks required).\n"
            "2️⃣ **FSc (11th-12th)**: FSc Pre-Medical (Biology, Chemistry, Physics). Rigorous preparation for MDCAT / NUMS exams.\n"
            "3️⃣ **Degrees**:\n"
            "   • Clinical: 5-Year MBBS / BDS + 1-Year House Job residency.\n"
            "   • Allied & Bio-Tech: 5-Year Pharm-D, DPT, or 4-Year BS Biotechnology & Biomedical Engineering.\n"
            "4️⃣ **Licensing**: PMDC permanent registration, FCPS Part-1 for clinical specialization, or USMLE / PLAB for overseas practice.\n\n"
            "Check the **Career Domains** tab for detailed semester-by-semester roadmaps!",
        ]
    },
    "business_roadmap": {
        "patterns": [
            "business roadmap", "finance roadmap", "how to become chartered accountant",
            "ca vs acca", "bba vs bs accounting and finance", "fintech roadmap",
            "careers in banking", "investment banking roadmap"
        ],
        "responses": [
            "📈 **Business, Finance & Fintech Roadmap**:\n\n"
            "1️⃣ **Matric (10th)**: Science or Arts with strong Mathematics and English foundations.\n"
            "2️⃣ **Intermediate (11th-12th)**: I.Com, ICS, or FSc Pre-Engineering/Pre-Medical (all streams eligible!). Prepare for IBA, LUMS, or NUST business school tests.\n"
            "3️⃣ **Undergraduate / Professional**:\n"
            "   • Degree Track: 4-Year BBA, BS Accounting & Finance, or BS Fintech.\n"
            "   • Chartered Track: CA (ICAP) or ACCA with 3-year mandatory articleship.\n"
            "4️⃣ **Specialization**: Master Financial Modeling (Excel, PowerBI), SQL, and CFA Level-1 for investment banking and corporate strategy.\n\n"
            "Visit the **Career Domains** explorer to view the complete milestone guide!",
        ]
    },
    "design_roadmap": {
        "patterns": [
            "ui ux designer roadmap", "how to become a designer", "architecture roadmap",
            "game design roadmap", "graphic design roadmap", "how to become an architect",
            "nca entry test", "interior design roadmap"
        ],
        "responses": [
            "🎨 **Creative Arts, Design & Architecture Roadmap**:\n\n"
            "1️⃣ **Matric (10th)**: Cultivate daily sketching, color theory, and spatial geometry.\n"
            "2️⃣ **Intermediate**: FSc Pre-Engineering (for B.Arch Architecture) or ICS/FA (for UI/UX, Game Design, Graphic Arts). Prepare creative portfolio for NCA / Indus Valley (IVS) / NUST-SADA studio tests.\n"
            "3️⃣ **Bachelor's**: 4-Year Bachelor of Design (B.Des) or 5-Year B.Arch. Master Figma, Blender, Adobe Creative Suite, or AutoCAD/Revit.\n"
            "4️⃣ **Portfolio Launch**: Publish case studies on Behance/Dribbble; target remote UI/UX roles or PCATP licensed architectural practice.\n\n"
            "Explore our visual design checklist in the **Career Domains** section!",
        ]
    },
    "law_roadmap": {
        "patterns": [
            "law roadmap", "how to become a lawyer", "how to become an advocate",
            "llb 5 years roadmap", "css examination preparation", "how to prepare for css",
            "lat test preparation", "international relations roadmap"
        ],
        "responses": [
            "⚖️ **Social Sciences, Law & Public Policy Roadmap**:\n\n"
            "1️⃣ **Matric (10th)**: Strong reading habits in English, world history, and social sciences; participate in speech/debates.\n"
            "2️⃣ **Intermediate**: FA, ICS, or FSc. Clear the mandatory HEC Law Admission Test (LAT) with >65 score.\n"
            "3️⃣ **Bachelor's**: 5-Year LLB (Honors), BS International Relations, or BS Psychology. Participate in Moot Courts and legal chamber internships.\n"
            "4️⃣ **Licensing & Public Office**: Pass Law-GAT for Bar Council Advocate enrollment; prepare for Civil Superior Services (CSS) competitive exams for elite civil service groups!\n\n"
            "Check out the **Career Domains** tab for complete details!",
        ]
    },
    "roadmap_by_stage": {
        "patterns": [
            "what should i do after matric for ai",
            "what is the roadmap after matric for ai",
            "roadmap after matric for ai",
            "roadmap after matric",
            "roadmap after 10th",
            "i am an fsc pre medical student how do i become a web developer",
            "can pre medical student do computer science",
            "fsc pre med to ai roadmap",
            "what to do after 10th for software engineering",
            "roadmap from matric to software engineer",
            "stage wise career path",
            "academic roadmap",
            "what should i study in 1st year bachelors",
            "intermediate to bachelor roadmap",
            "how to switch from pre medical to computer science",
            "deficiency math for pre medical",
            "ics to software engineering roadmap",
            "matric to data science roadmap",
            "how to become a software engineer starting from school"
        ],
        "responses": [
            "🎓 **Multi-Stage Academic & Career Roadmap**:\n\n"
            "Our system maps your exact progression through 4 critical academic stages:\n"
            "1️⃣ **Stage 1 (Matric / SSC)**: Key subject foundations (Math, Physics, CS) and problem-solving habits.\n"
            "2️⃣ **Stage 2 (Intermediate / HSSC)**: Stream selection (ICS/FSc/DAE) and entrance test preparation (NET, FAST, ECAT, MDCAT).\n"
            "3️⃣ **Stage 3 (Bachelor's / BS)**: Accredited 4-year curriculum, Year 1-4 milestones, and FYP guidance.\n"
            "4️⃣ **Stage 4 (Post-Bachelor's)**: Entry industry roles, certifications (AWS, OSCP, PMP), and MS/PhD pathways.\n\n"
            "💡 *Pro-Tip*: If you have an FSc Pre-Medical background, HEC officially allows entry into BS Computer Science / BSAI with 2 deficiency Math courses in Year 1! Explore the **Career Domains** tab for interactive step-by-step checklists."
        ]
    },
    "domain_comparison": {
        "patterns": [
            "compare cybersecurity vs cloud devops",
            "cybersecurity or cloud devops",
            "options after fsc pre engineering besides engineering",
            "data science vs artificial intelligence",
            "web development vs app development",
            "which is better ai or web development",
            "difference between computer science and software engineering",
            "medical vs engineering which is better",
            "ca vs bba which is better",
            "compare fields",
            "compare cs tracks"
        ],
        "responses": [
            "⚖️ **Domain & Track Comparison**:\n\n"
            "• **Cybersecurity vs Cloud / DevOps**: Cybersecurity focuses on defense, ethical hacking (BurpSuite, OSCP), and SIEM telemetry. Cloud/DevOps focuses on distributed infrastructure (AWS, Docker, Kubernetes, Terraform) and high-availability uptime. Both have massive global demand ($75k-$140k+).\n\n"
            "• **AI / Machine Learning vs Full-Stack Web**: AI requires heavy linear algebra, calculus, and PyTorch experimentation. Web development provides fast visual feedback, rapid MVP building, and abundant freelance/remote job openings.\n\n"
            "• **FSc Pre-Engineering Non-Engineering Options**: Pre-Engineering students can apply to **ALL computing fields** (BSCS, BSAI, BSSE), **Architecture** (B.Arch), **Fintech / Business** (BBA, CA), and **Actuarial Science**!\n\n"
            "Head to the **Career Domains** tab to compare all 6 major fields and 8 CS sub-tracks side-by-side!"
        ]
    },
    "post_bachelor_guidance": {
        "patterns": [
            "what to do after bachelors",
            "what should i do after graduation",
            "what to do after graduation",
            "what should i do after graduation masters or job",
            "higher studies after bs",
            "ms or job after bachelors",
            "phd pathways after bs",
            "certifications after graduation",
            "css exam guidance",
            "how to prepare for css pms",
            "switching fields after graduation",
            "post bachelors roadmap",
            "best certifications for software engineers",
            "study abroad after bachelors",
            "should i do masters or job"
        ],
        "responses": [
            "🚀 **Post-Bachelor's & Career Advancement Guidance**:\n\n"
            "1️⃣ **Direct Industry Route**: Secure an Associate / Junior role, master production Git & CI/CD, and target certifications (AWS Solutions Architect, CKA, or Security+).\n"
            "2️⃣ **Higher Studies (MS/PhD)**: For research roles in AI or Robotics, an MS (via Fulbright, DAAD, Erasmus, or HEC scholarships) gives high ROI.\n"
            "3️⃣ **Civil Services (CSS / PMS)**: Any 16-year Bachelor's degree makes you eligible for FPSC CSS examinations (BPS-17 federal allocations: Foreign Service, Police, Administration).\n"
            "4️⃣ **Global Remote / Freelancing**: Build a verified GitHub portfolio or Upwork profile ($35 - $80/hr) targeting US/EU startups."
        ]
    },
    "goodbye": {
        "patterns": [
            "goodbye", "bye", "see you", "see you later", "exit", "quit",
            "thanks bye", "thank you goodbye", "farewell", "take care",
            "that's all", "that's it", "done", "nothing more", "good night"
        ],
        "responses": [
            "Goodbye! Best of luck with your career journey! 🌟",
            "Take care! Remember, the right career is one that aligns with both your strengths and passions. 👋",
            "Farewell! Keep learning and growing. Feel free to come back anytime! 🚀",
        ]
    },
    "thanks": {
        "patterns": [
            "thank you", "thanks", "thank you so much", "thanks a lot",
            "that helped", "great help", "appreciated", "very helpful"
        ],
        "responses": [
            "You're welcome! Happy to help! 😊",
            "Glad I could assist! Anything else you'd like to know?",
            "My pleasure! Is there anything else I can help you with?",
        ]
    },
    "unknown": {
        "patterns": [],
        "responses": [
            "I'm specialized in career counseling for IT professionals. "
            "I can help with: career recommendations, skill development, course suggestions, "
            "career roadmaps, and career information. What would you like to know?",
            "I didn't quite understand that. Could you rephrase? "
            "I'm here to help with career guidance, skill development, and academic planning.",
        ]
    }
}


# ═══════════════════════════════════════════════════════════════
# NLP PIPELINE
# ═══════════════════════════════════════════════════════════════
class NLPPipeline:
    """
    Text preprocessing pipeline using NLTK.
    Handles: normalization, tokenization, lemmatization, stopword removal.
    """

    def __init__(self):
        self._nltk_ready = False
        self._init_nltk()

    def _init_nltk(self):
        try:
            import nltk
            resource_paths = {
                'punkt': 'tokenizers/punkt',
                'punkt_tab': 'tokenizers/punkt_tab',
                'stopwords': 'corpora/stopwords',
                'wordnet': 'corpora/wordnet',
                'averaged_perceptron_tagger': 'taggers/averaged_perceptron_tagger'
            }
            for res_name, res_path in resource_paths.items():
                try:
                    nltk.data.find(res_path)
                except LookupError:
                    try:
                        nltk.download(res_name, quiet=True)
                    except Exception:
                        pass
            from nltk.corpus import stopwords
            from nltk.stem import WordNetLemmatizer
            self.stop_words  = set(stopwords.words('english'))
            self.lemmatizer  = WordNetLemmatizer()
            self._nltk_ready = True
        except Exception:
            self._nltk_ready = False

    def process(self, text: str) -> str:
        """Full NLP preprocessing pipeline."""
        text = text.lower().strip()
        text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
        text = re.sub(r'\s+', ' ', text).strip()

        if not self._nltk_ready:
            return text

        try:
            import nltk
            tokens = nltk.word_tokenize(text)
            keep_words = {'what', 'which', 'how', 'when', 'where', 'who', 'why',
                          'not', 'no', "n't", 'can', 'should', 'would', 'could',
                          'do', 'does', 'am', 'is', 'are'}
            tokens = [t for t in tokens if t not in self.stop_words or t in keep_words]
            tokens = [self.lemmatizer.lemmatize(t) for t in tokens]
            return ' '.join(tokens)
        except Exception:
            return text


# ═══════════════════════════════════════════════════════════════
# INTENT CLASSIFIER
# ═══════════════════════════════════════════════════════════════
class IntentClassifier:
    """TF-IDF + Logistic Regression intent classifier."""

    def __init__(self, nlp: NLPPipeline):
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.linear_model import LogisticRegression

        self.nlp         = nlp
        self.vectorizer  = TfidfVectorizer(ngram_range=(1, 2), max_features=5000)
        self.clf         = LogisticRegression(max_iter=1000, C=5.0, solver='lbfgs', random_state=42)
        self.label_map   = {}
        self._trained    = False

    def build_training_data(self):
        """Build training corpus from INTENTS dictionary."""
        X, y = [], []
        for intent, data in INTENTS.items():
            for pattern in data['patterns']:
                processed = self.nlp.process(pattern)
                X.append(processed)
                y.append(intent)
        return X, y

    def train(self):
        """Train the intent classifier."""
        X, y = self.build_training_data()
        X_tfidf = self.vectorizer.fit_transform(X)
        self.clf.fit(X_tfidf, y)
        self._trained = True
        print(f"  Intent classifier trained on {len(X)} patterns, {len(set(y))} intents.")

    def predict(self, text: str, threshold: float = 0.25) -> tuple:
        """Predict intent and confidence for a user query."""
        if not self._trained:
            self.train()

        processed = self.nlp.process(text)
        vec       = self.vectorizer.transform([processed])
        proba     = self.clf.predict_proba(vec)[0]
        classes   = self.clf.classes_
        top_idx   = int(proba.argmax())
        confidence = float(proba[top_idx])

        if confidence < threshold:
            return 'unknown', confidence

        return classes[top_idx], confidence

    def save(self, path: str):
        with open(path, 'wb') as f:
            pickle.dump({'vectorizer': self.vectorizer, 'clf': self.clf}, f)

    def load(self, path: str):
        with open(path, 'rb') as f:
            data = pickle.load(f)
        self.vectorizer = data['vectorizer']
        self.clf        = data['clf']
        self._trained   = True


# ═══════════════════════════════════════════════════════════════
# ENTITY EXTRACTOR
# ═══════════════════════════════════════════════════════════════
class EntityExtractor:
    """Rule-based entity extractor for career-related queries."""

    CAREER_KEYWORDS = [
        "software engineer", "data scientist", "web developer", "network engineer",
        "cybersecurity", "ai engineer", "machine learning", "database administrator",
        "ux designer", "mobile developer", "cloud engineer", "devops", "qa engineer",
        "software developer", "data architect", "systems analyst", "project manager",
        "business analyst", "security analyst", "data engineer", "frontend", "backend",
        "full stack", "ios developer", "android developer", "solutions architect",
    ]

    SUBJECT_KEYWORDS = [
        "mathematics", "programming", "algorithms", "data structures",
        "computer networks", "operating systems", "software engineering",
        "electronics", "computer architecture", "communication",
        "machine learning", "artificial intelligence", "databases", "security"
    ]

    STAGE_KEYWORDS = {
        'matric': ['matric', '10th', 'ssc', 'grade 9', 'grade 10', 'school'],
        'intermediate': ['fsc', 'ics', '11th', '12th', 'hssc', 'pre-medical', 'pre medical', 'pre-engineering', 'pre engineering', 'icom', 'fa', 'dae', 'college'],
        'bachelors': ['bachelors', 'bs', 'bsc', 'undergrad', 'university', '1st year', '2nd year', '3rd year', '4th year', 'fyp'],
        'post_bachelors': ['master', 'masters', 'ms', 'phd', 'graduate', 'post grad', 'css', 'pms', 'certification']
    }

    TARGET_FIELD_KEYWORDS = {
        'ai_ml': ['ai', 'artificial intelligence', 'machine learning', 'deep learning', 'nlp', 'computer vision'],
        'fullstack_web': ['web developer', 'web development', 'frontend', 'backend', 'full stack', 'mern', 'react'],
        'mobile_app': ['mobile app', 'app development', 'flutter', 'android', 'ios', 'react native'],
        'data_science': ['data science', 'data scientist', 'data analyst', 'business intelligence', 'power bi'],
        'cybersecurity': ['cybersecurity', 'cyber security', 'ethical hacking', 'penetration testing', 'soc analyst'],
        'cloud_devops': ['cloud', 'devops', 'aws', 'docker', 'kubernetes', 'sre', 'solutions architect'],
        'game_dev': ['game development', 'game dev', 'unity', 'unreal engine', 'game designer'],
        'ui_ux_design': ['ui ux', 'ux design', 'ui designer', 'product design', 'figma'],
        'medical_allied_health': ['medical', 'mbbs', 'bds', 'doctor', 'pharmacy', 'dpt', 'biotech'],
        'engineering_architecture': ['engineering', 'mechanical engineer', 'electrical engineer', 'civil engineer', 'architecture'],
        'business_finance_commerce': ['business', 'finance', 'bba', 'ca', 'chartered accountancy', 'acca', 'cfa', 'accounting'],
        'law_civil_services_social_sciences': ['law', 'llb', 'lawyer', 'advocate', 'lat', 'css', 'pms', 'civil services'],
        'pure_sciences_mathematics': ['mathematics', 'pure math', 'physics', 'actuarial science', 'statistics']
    }

    def extract(self, text: str) -> dict:
        text_lower = text.lower()
        entities = {'careers': [], 'subjects': [], 'skills': [], 'education_stage': None, 'target_field': None}

        for career in self.CAREER_KEYWORDS:
            if career in text_lower:
                entities['careers'].append(career)

        for subject in self.SUBJECT_KEYWORDS:
            if subject in text_lower:
                entities['subjects'].append(subject)

        for stage, keywords in self.STAGE_KEYWORDS.items():
            if any(kw in text_lower for kw in keywords):
                entities['education_stage'] = stage
                break

        for field_id, keywords in self.TARGET_FIELD_KEYWORDS.items():
            if any(kw in text_lower for kw in keywords):
                entities['target_field'] = field_id
                break

        return entities


# ═══════════════════════════════════════════════════════════════
# CONTEXT MANAGER
# ═══════════════════════════════════════════════════════════════
class ContextManager:
    """Manages conversation context for multi-turn interactions."""

    def __init__(self):
        self.reset()

    def reset(self):
        self.history           = []
        self.last_intent       = None
        self.mentioned_careers = []
        self.user_profile      = None

    def update(self, user_msg: str, bot_response: str,
               intent: str, entities: dict):
        self.history.append({
            'user':     user_msg,
            'bot':      bot_response,
            'intent':   intent,
            'entities': entities
        })
        self.last_intent = intent
        self.mentioned_careers.extend(entities.get('careers', []))

    def get_context_summary(self) -> str:
        if not self.history:
            return ""
        last = self.history[-1]
        return f"Previous intent: {last['intent']} | Careers discussed: {', '.join(self.mentioned_careers[-3:])}"


# ═══════════════════════════════════════════════════════════════
# CHATBOT ENGINE
# ═══════════════════════════════════════════════════════════════
class CareerCounselorBot:
    """Main chatbot engine."""

    def __init__(self):
        self.nlp         = NLPPipeline()
        self.classifier  = IntentClassifier(self.nlp)
        self.extractor   = EntityExtractor()
        self.context     = ContextManager()
        self._model      = None
        self._meta       = None
        self._preproc    = None

        self.classifier.train()

    def _load_prediction_service(self):
        if self._model is not None:
            return True
        try:
            model_keras = os.path.join(MODEL_DIR, 'ann_career_model.keras')
            model_pkl   = os.path.join(MODEL_DIR, 'ann_career_model.pkl')
            preproc_path = os.path.join(MODEL_DIR, 'preprocessor.pkl')
            meta_path  = os.path.join(MODEL_DIR, 'preprocessing_metadata.json')

            if os.path.exists(model_keras):
                import tensorflow as tf
                self._model = tf.keras.models.load_model(model_keras)
                self._engine = "keras"
            elif os.path.exists(model_pkl):
                with open(model_pkl, 'rb') as f:
                    self._model = pickle.load(f)
                self._engine = "sklearn"

            with open(preproc_path, 'rb') as f:
                self._preproc = pickle.load(f)
            with open(meta_path) as f:
                self._meta = json.load(f)
            return True
        except Exception as e:
            print(f"  Could not load prediction model: {e}")
            return False

    def respond(self, user_message: str,
                student_profile: Optional[dict] = None) -> dict:
        intent, confidence = self.classifier.predict(user_message)
        entities = self.extractor.extract(user_message)
        self.context.user_profile = student_profile

        response    = ""
        predictions = None
        roadmap_card = None

        if intent in INTENTS:
            intent_data   = INTENTS[intent]
            needs_profile = intent_data.get('needs_profile', False)

            if needs_profile and student_profile is not None:
                predictions = self._get_predictions(student_profile)
                if predictions:
                    response = self._format_prediction_response(predictions)
                else:
                    response = random.choice(intent_data['responses'])
            elif needs_profile and student_profile is None:
                response = (
                    "I'd love to give you a personalized recommendation! "
                    "Please complete your **Academic & Skills Assessment** first, "
                    "and I'll analyze your profile using our AI model. 🎯"
                )
            else:
                response = random.choice(intent_data['responses'])
        else:
            response = random.choice(INTENTS['unknown']['responses'])

        # Enrich with structured roadmap card when stage or target domain is queried
        if intent in ['roadmap_by_stage', 'career_roadmap'] or entities.get('education_stage') or entities.get('target_field'):
            try:
                try:
                    from src.recommendation.stage_roadmaps import stage_roadmap_generator
                except ImportError:
                    from recommendation.stage_roadmaps import stage_roadmap_generator
                stage = entities.get('education_stage') or 'intermediate'
                field = entities.get('target_field') or 'ai_ml'
                msg_lower = user_message.lower()
                bg = "ics"
                if "pre medical" in msg_lower or "pre-medical" in msg_lower or "bio" in msg_lower:
                    bg = "fsc_pre_med"
                elif "pre engineering" in msg_lower or "pre-engineering" in msg_lower:
                    bg = "fsc_pre_eng"
                elif "dae" in msg_lower:
                    bg = "dae"

                res = stage_roadmap_generator.generate_personalized_roadmap(
                    current_education_level=stage,
                    academic_background=bg,
                    target_domain=field
                )
                if res and res.get('sliced_progression'):
                    first_st = res['sliced_progression'][0]['data']
                    roadmap_card = {
                        'target_domain': res['target_domain'],
                        'bridge_advisory': res['bridge_advisory'],
                        'current_stage': res['current_stage'],
                        'stages_count': len(res['sliced_progression']),
                        'first_stage': res['sliced_progression'][0]
                    }
                    extra = f"\n\n📍 **Your Immediate Stage ({first_st.get('title')})**:\n"
                    if 'key_subjects' in first_st:
                        extra += f"• **Key Subjects**: {', '.join(first_st['key_subjects'][:3])}\n"
                    if 'required_entry_tests' in first_st:
                        extra += f"• **Target Entry Tests**: {', '.join(first_st['required_entry_tests'][:3])}\n"
                    if 'relevant_degrees' in first_st:
                        extra += f"• **Degree Programs**: {', '.join(first_st['relevant_degrees'][:3])}\n"
                    if res.get('bridge_advisory') and res['bridge_advisory']['rules']:
                        extra += f"⚠️ **Bridge Advisory**: {res['bridge_advisory']['rules'][0]['description']}\n"
                    
                    if intent in ['roadmap_by_stage', 'career_roadmap']:
                        response = response + extra
                    elif intent == 'unknown':
                        intent = 'roadmap_by_stage'
                        response = INTENTS['roadmap_by_stage']['responses'][0] + extra
            except Exception:
                pass

        self.context.update(user_message, response, intent, entities)

        return {
            'response':     response,
            'intent':       intent,
            'confidence':   confidence,
            'predictions':  predictions,
            'roadmap_card': roadmap_card,
            'entities':     entities,
            'context':      self.context.get_context_summary()
        }

    def _get_predictions(self, student_profile: dict) -> Optional[list]:
        if not self._load_prediction_service():
            return None

        try:
            import pandas as pd
            import numpy as np

            profile_df = pd.DataFrame([student_profile])

            # Apply binary feature encodings matching Phase 2 preprocessing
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
                if col in profile_df.columns:
                    profile_df[col] = profile_df[col].astype(str).str.strip().str.lower().map(binary_yesno_map).fillna(0)
            for col, m in binary_other_maps.items():
                if col in profile_df.columns:
                    profile_df[col] = profile_df[col].astype(str).str.strip().map(m).fillna(0)

            X = self._preproc.transform(profile_df)
            X = np.asarray(X, dtype=np.float32)

            if getattr(self, '_engine', 'keras') == 'keras' and hasattr(self._model, 'predict'):
                proba = self._model.predict(X, verbose=0)[0]
            else:
                proba = self._model.predict_proba(X)[0]
            proba = np.asarray(proba, dtype=np.float32)

            label_map = self._meta['label_map']
            top5_idx  = np.argsort(proba)[::-1][:5]

            return [
                {
                    'rank':       i + 1,
                    'career':     label_map[str(idx)],
                    'confidence': float(proba[idx]),
                    'note':       'Model estimate. Not a guarantee of career suitability.'
                }
                for i, idx in enumerate(top5_idx)
            ]
        except Exception as e:
            print(f"  Prediction error: {e}")
            return None

    def _format_prediction_response(self, predictions: list) -> str:
        lines = ["🎯 **Based on your profile, here are your top career matches:**\n"]
        for p in predictions:
            stars = "⭐" * min(5, int(p['confidence'] * 10))
            lines.append(
                f"**#{p['rank']} {p['career']}** — {p['confidence']*100:.1f}% match {stars}"
            )
        lines.append(
            "\n> *These scores are AI model estimates based on patterns in training data. "
            "They are not a guarantee of career suitability. Explore each career to find "
            "what truly aligns with your goals and interests.*"
        )
        return "\n".join(lines)

    def reset_conversation(self):
        self.context.reset()


def train_and_save_chatbot():
    print("=" * 70)
    print("PHASE 6 — NLP CHATBOT TRAINING")
    print("=" * 70)

    bot = CareerCounselorBot()

    clf_path = os.path.join(MODEL_DIR, 'intent_classifier.pkl')
    bot.classifier.save(clf_path)
    print(f"  -> Intent classifier saved: {clf_path}")

    intents_path = os.path.join(NLP_DIR, 'intents.json')
    os.makedirs(NLP_DIR, exist_ok=True)
    with open(intents_path, 'w', encoding='utf-8') as f:
        json.dump(INTENTS, f, indent=2)
    print(f"  -> Intents dataset saved: {intents_path}")

    test_queries = [
        "Hello there!",
        "Which career is suitable for me?",
        "What skills do I need to become a software engineer?",
        "What is the difference between a data scientist and an AI engineer?",
        "What courses should I study for machine learning?",
        "How can I improve my technical skills?",
        "Goodbye!",
    ]

    print("\n--- Sample Intent Classifications ---")
    for q in test_queries:
        intent, conf = bot.classifier.predict(q)
        print(f"  Input  : {q}")
        print(f"  Intent : {intent} ({conf*100:.1f}%)")
        result = bot.respond(q)
        print(f"  Response: {result['response'][:100]}...")
        print()

    print("=" * 70)
    print("PHASE 6 COMPLETE — Chatbot trained and ready.")
    print("=" * 70)
    return bot


if __name__ == '__main__':
    train_and_save_chatbot()
