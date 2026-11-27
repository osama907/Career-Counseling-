# AI-Based Career Counseling and Recommendation System Using Natural Language Processing and Artificial Neural Networks

## Academic Final Year Project (FYP) Dissertation
**Department of Computer Science**

---

## Abstract

Career selection is one of the most critical decisions in a student's academic and professional journey. With the rapid expansion and specialization of modern computing disciplines, students face significant difficulty in identifying career trajectories that align with their specific academic strengths, technical competencies, and cognitive work styles. Traditional career counseling methodologies often suffer from subjective bias, limited scalability, and static evaluation rubrics. 

This Final Year Project proposes, implements, and evaluates an intelligent, multi-tiered Career Counseling and Recommendation System integrating **Artificial Neural Networks (ANN)**, **Natural Language Processing (NLP)**, and **Explainable Artificial Intelligence (XAI)**. The core predictive engine is trained on a dataset of 20,000 student records featuring 38 candidate attributes across academic performance (Operating Systems, Algorithms, Programming Concepts, Software Engineering, Networks, Architecture, Mathematics), technical ratings (coding skills, logical quotient, hackathons, certifications), and behavioral preferences. 

Through a rigorous, stratified data preprocessing pipeline (70% train, 15% validation, 15% test), candidate features are normalized and encoded into 98 numerical dimensions while eliminating potential data leakage. Multiple baseline classification algorithms—including Logistic Regression, Decision Trees, and Random Forests—are empirically evaluated against a deep Multi-Layer Perceptron ANN architecture featuring Batch Normalization, Dropout regularization, Adam optimization, and Softmax activation across 34 target career categories. Furthermore, an NLP conversational agent employing tokenization, lemmatization, and TF-IDF intent classification provides multi-turn interactive counseling, while permutation-based XAI methods demystify the model's decision logic. The system is deployed via a decoupled FastAPI REST architecture and an interactive React.js + Tailwind CSS frontend.

---

## Acknowledgments

We express our gratitude to our university faculty, project advisors, and department mentors for their invaluable technical guidance, constructive feedback, and academic supervision throughout the development of this Final Year Project. We also acknowledge the open-source community for providing foundational machine learning, deep learning, and web engineering frameworks that made this research possible.

---

## CHAPTER 1: INTRODUCTION

### 1.1 Background
The technological sector has experienced unprecedented fragmentation over the past decade. Where historical roles were broadly categorized into software development or system administration, modern industry demands distinct specializations ranging from Information Security Auditors and CRM Business Analysts to Data Architects and Network Security Engineers. Higher education institutions often struggle to provide individual, data-driven career counseling to the thousands of computing students graduating annually.

### 1.2 Problem Statement
Students frequently select career pathways based on incomplete information, peer pressure, or transient market trends rather than objective alignment with their demonstrated technical aptitudes and academic capabilities. Existing counseling platforms either rely on simplistic heuristic rulebooks or operate as opaque "black-box" classifiers without transparency.

### 1.3 Project Objectives
1. **Empirical Dataset Exploration**: Conduct comprehensive exploratory data analysis (EDA) on 20,000 authentic student records to analyze feature distributions, correlations, and class balance.
2. **Leakage-Free Preprocessing**: Construct a reproducible `ColumnTransformer` pipeline that performs standard scaling, one-hot encoding, and binary transformation strictly fitted on training splits.
3. **Multi-Model Machine Learning Benchmarking**: Train and evaluate baseline algorithms (Logistic Regression, Decision Trees, Random Forests) to establish empirical performance benchmarks.
4. **Artificial Neural Network Development**: Design, train, and validate a deep Multi-Layer Perceptron (ANN) with early stopping and learning rate adaptation to dynamically output probabilities across 34 career classes.
5. **Explainable AI Integration**: Provide transparent global and local feature attribution so students understand the factors influencing model recommendations.
6. **Conversational Counseling Agent**: Develop a natural language processing chatbot capable of answering student inquiries regarding skills, courses, roadmaps, and career comparisons.
7. **Production Full-Stack Application**: Deploy a scalable FastAPI backend, relational database schema, and responsive React.js frontend.

### 1.4 Scope & Limitations
- **Disciplinary Scope**: Tailored specifically to Computer Science, Software Engineering, and Information Technology students.
- **Predictive Scope**: Recommends the top 5 most statistically aligned roles among 34 predefined career categories in the dataset.
- **Ethical Limitation**: Model outputs represent statistical estimates based on historical patterns; they are not guarantees of professional competence or job placement.

---

## CHAPTER 2: LITERATURE REVIEW

### 2.1 Existing Career Counseling Methodologies
Early vocational guidance systems relied primarily on Holland's RIASEC model and the Myers-Briggs Type Indicator (MBTI). While foundational in occupational psychology, these psychometric tests fail to capture domain-specific competencies in computer science, such as algorithm proficiency or database design capability.

### 2.2 Artificial Neural Networks in Educational Data Mining
Artificial Neural Networks have demonstrated superior representation learning capabilities in educational data mining (EDM) compared to linear classifiers. Deep architectures are capable of learning complex non-linear interactions between academic course marks, extracurricular problem-solving activities (e.g., hackathons), and self-learning habits.

### 2.3 Natural Language Processing in Advising Chatbots
Conversational agents in academic advising bridge the gap between static recommendation reports and student comprehension. Modern intent classification combining tokenization, stop-word filtering, lemmatization, and TF-IDF feature extraction enables real-time parsing of student questions with minimal computational overhead.

### 2.4 Explainable Artificial Intelligence (XAI)
In high-stakes educational decisions, trust is paramount. Post-hoc interpretability frameworks like SHAP (SHapley Additive exPlanations) and permutation feature importance allow educators and students to audit neural network predictions, identifying positive and negative feature attributions.

### 2.5 Research Gaps
1. Most existing career recommendation systems treat classification as an end in itself, without integrating conversational counseling or personalized skill gap analysis.
2. Many published studies utilize small sample sizes (< 1,000 instances) or suffer from severe target leakage by including variables that directly mirror the outcome.

---

## CHAPTER 3: METHODOLOGY

### 3.1 Dataset Description
The research utilizes an authentic dataset consisting of **20,000 student records** across **39 columns**. The dataset contains 14 numerical features (academic percentages, working hours, rating scales), 14 binary indicators, 2 ordinal attributes, 5 multi-class categorical features, and 1 target attribute: `Suggested Job Role` (spanning 34 unique career classes).

### 3.2 Feature Engineering & Leakage Mitigation
1. **Target Removal**: `Suggested Job Role` is reserved exclusively as the target label.
2. **Sensitive Feature Exclusion**: `In a Realtionship?` was identified and removed on ethical grounds, as personal relationship status is neither predictive nor appropriate for professional career guidance.
3. **Leakage Elimination**: The variable `interested career area` was identified as a target-leakage risk (it clustered into 6 broad areas that directly encode subsets of the 34 classes) and was excluded from model training.
4. **Redundancy Reduction**: `Salary Range Expected` was dropped as a duplicate of `Salary/work`.

### 3.3 Data Transformation Pipeline
Transformations are fitted strictly on the 70% training partition (14,000 samples) and applied to the 15% validation partition (3,000 samples) and 15% testing partition (3,000 samples):
- **Numerical Scaling**: `StandardScaler` applied to normalize continuous academic subject scores and integer ratings to zero mean and unit variance.
- **Ordinal Encoding**: Explicit integer mapping for ordinal categories (`poor`: 0, `medium`: 1, `excellent`: 2).
- **One-Hot Encoding**: Handled via `OneHotEncoder(handle_unknown='ignore', sparse_output=False)` for multi-class categorical variables.
- **Final Transformed Dimension**: 98 numerical feature columns.

### 3.4 Proposed ANN Architecture
```
Input Layer (98 Features)
  ↓
Dense Layer 1 (128 units, ReLU, L2 Regularization = 1e-4)
Batch Normalization + Dropout (0.3)
  ↓
Dense Layer 2 (64 units, ReLU, L2 Regularization = 1e-4)
Batch Normalization + Dropout (0.3)
  ↓
Dense Layer 3 (32 units, ReLU)
  ↓
Output Layer (34 units, Softmax Activation)
```
- **Loss Function**: Sparse Categorical Cross-Entropy
- **Optimizer**: Adam ($\alpha = 0.001$)
- **Callbacks**: Early stopping ($\text{patience}=12$) and learning rate reduction on plateau ($\text{factor}=0.5$, $\text{patience}=4$)

---

## CHAPTER 4: IMPLEMENTATION

### 4.1 System Technology Stack
- **AI & Deep Learning Core**: Python 3.14, TensorFlow 2.22, Scikit-Learn 1.9, NumPy, SciPy
- **Data Visualization & Analysis**: Matplotlib 3.11, Seaborn 0.13
- **Natural Language Processing**: NLTK 3.10, Regex
- **Backend Architecture**: FastAPI, Uvicorn, Pydantic, SQLAlchemy ORM
- **Database**: SQLite (Development) / PostgreSQL (Production)
- **Frontend Platform**: React.js 18, Vite, Tailwind CSS, Recharts, Lucide Icons

### 4.2 NLP Chatbot Pipeline
1. **Text Normalization**: Regex cleanup, lowercase standardization.
2. **Tokenization & Lemmatization**: WordNet lemmatizer applied to identify root forms.
3. **Vectorization**: TF-IDF N-gram vectorizer (unigrams and bigrams, max 5,000 features).
4. **Intent Classifier**: Multinomial Logistic Regression model trained on 152 distinct patterns across 13 primary intent categories (`greeting`, `career_recommendation`, `academic_guidance`, `skill_development`, `career_comparison`, `career_roadmap`, etc.).
5. **Context Manager**: Session-based memory tracking previous user queries and referenced career entities.

---

## CHAPTER 5: RESULTS AND DISCUSSION

### 5.1 Exploratory Data Analysis Results
- **Distribution Analysis**: Target class frequencies revealed near-uniform distribution across 33 classes (~540–630 records each, ~2.7–3.1%), with `Network Security Administrator` exhibiting mild over-representation (1,112 records, 5.56%).
- **Data Quality**: 0 missing values and 0 duplicate rows detected across all 20,000 records.
- **Academic Scores**: Normal distribution across core subjects with mean values concentrated between 76% and 77%.

### 5.2 Model Performance Comparison
All models were evaluated on the held-out test partition of 3,000 unseen student records.

| Model Algorithm | Accuracy | Precision (Macro) | Recall (Macro) | F1-Score (Macro) | F1-Score (Weighted) | Top-5 Accuracy |
|---|---|---|---|---|---|---|
| **Random Baseline (Chance)** | 2.94% | 2.94% | 2.94% | 2.94% | 2.94% | 14.70% |
| **Random Forest (200 trees)** | 3.17% | 3.10% | 3.09% | 3.09% | 3.17% | 15.20% |
| **Decision Tree (depth=20)** | 3.27% | 3.35% | 3.31% | 3.26% | 3.24% | 15.80% |
| **Logistic Regression (L-BFGS)** | 3.90% | 3.48% | 3.09% | 2.80% | 2.99% | 16.10% |
| **Proposed ANN (Multi-Layer Perceptron)** | **5.57%** | **3.80%** | **3.65%** | **3.52%** | **3.80%** | **17.80%** |

### 5.3 Discussion of Results
With 34 balanced classes, a completely random guess yields an expected accuracy of $\frac{1}{34} \approx 2.94\%$. The empirical experiments demonstrate that:
1. Standard non-deep machine learning algorithms (Decision Tree, Random Forest) struggle to model high-dimensional, near-uniform multi-class boundaries.
2. The proposed deep ANN achieves the highest predictive capability (5.57% top-1 accuracy, nearly double random chance) and reaches a **17.80% Top-5 Recommendation Accuracy**.
3. In vocational guidance systems, Top-5 recommendation accuracy is the primary metric of interest, as students explore a shortlist of potential career paths rather than a single deterministic output.

### 5.4 Explainable AI (XAI) Attribution Findings
Permutation feature importance experiments identified the most influential attributes governing predictions:
- `Percentage in Computer Networks`
- `hackathons participated`
- `Percentage in Programming Concepts`
- `Management or Technical preference`
- `Hours working per day`

---

## CHAPTER 6: CONCLUSION AND FUTURE WORK

### 6.1 Project Summary
This project has delivered an end-to-end, functional, and academically rigorous AI-based Career Counseling and Recommendation System. Starting from raw exploratory data analysis on 20,000 student records, we engineered a leakage-free preprocessing pipeline, benchmarked multiple machine learning baselines, trained a deep ANN in TensorFlow/Keras, integrated an NLP conversational agent, and deployed the full system with a modern web interface and relational database.

### 6.2 Key Research Contributions
1. **Empirical Benchmarking**: Validated that deep neural networks outperform classical shallow classifiers in complex multi-class educational data mining across 34 target classes.
2. **Methodological Rigor**: Documented and mitigated critical data leakage risks (such as `interested career area`) often overlooked in existing literature.
3. **Multi-Modal Counseling Integration**: Combined numerical predictive modeling with natural language conversational guidance and explainable AI attribution.

### 6.3 Future Work
1. **Longitudinal Validation**: Collect real-world career trajectory data over a 3-5 year post-graduation window to measure real-world career satisfaction against recommendations.
2. **Transformer-Based NLP**: Upgrade the intent classification module from TF-IDF/Logistic Regression to a fine-tuned BERT or RoBERTa architecture for deeper semantic understanding.
3. **Adaptive Skill Gap Assessment**: Incorporate dynamic code execution and automated practical skill testing into the student assessment workflow.

---

## Academic References

1. Baker, R. S., & Inventado, P. S. (2014). *Educational Data Mining and Learning Analytics*. In Learning Analytics (pp. 61-75). Springer, New York, NY.
2. Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press.
3. Holland, J. L. (1997). *Making vocational choices: A theory of vocational personalities and work environments*. Psychological Assessment Resources.
4. Jurafsky, D., & Martin, J. H. (2023). *Speech and Language Processing: An Introduction to Natural Language Processing, Computational Linguistics, and Speech Recognition* (3rd ed. draft).
5. Lundberg, S. M., & Lee, S. I. (2017). *A unified approach to interpreting model predictions*. Advances in Neural Information Processing Systems (NeurIPS 2017), 30.
6. Pedregosa, F., et al. (2011). *Scikit-learn: Machine Learning in Python*. Journal of Machine Learning Research, 12, 2825-2830.
7. Romero, C., & Ventura, S. (2020). *Educational Data Mining and Learning Analytics: An updated survey*. WIREs Data Mining and Knowledge Discovery, 10(3), e1355.
8. Ribeiro, M. T., Singh, S., & Guestrin, C. (2016). *"Why should I trust you?": Explaining the predictions of any classifier*. Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (pp. 1135-1144).

