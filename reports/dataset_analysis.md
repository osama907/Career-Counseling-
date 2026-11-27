# Dataset Analysis Report
## AI-Based Career Counseling and Recommendation System
### Phase 1: Exploratory Data Analysis

---

> [!IMPORTANT]
> The original dataset (`career_pred.csv`) has NOT been modified. All analysis is performed on a read-only copy placed in `data/raw/`. Provenance of the dataset is unknown — it appears to be a synthetic academic dataset commonly shared on Kaggle for career prediction tasks. This limitation is documented throughout.

---

## 1. Dataset Overview

| Property | Value |
|---|---|
| **File** | `career_pred.csv` |
| **Total Records** | 20,000 |
| **Total Columns** | 39 |
| **Input Features** | 37 (before exclusions) |
| **Target Column** | `Suggested Job Role` |
| **Target Classes** | 34 |
| **Missing Values** | None detected |
| **Duplicate Rows** | None detected |
| **Source / Provenance** | Unknown — likely synthetic academic dataset |
| **License** | Unknown — usage restricted to academic/educational purposes |

---

## 2. Column Inventory (All 39 Columns)

| # | Column Name | Type | Unique Values | Notes |
|---|---|---|---|---|
| 1 | Acedamic percentage in Operating Systems | Numerical | ~35 | Academic score (60–94) |
| 2 | percentage in Algorithms | Numerical | ~35 | Academic score (60–94) |
| 3 | Percentage in Programming Concepts | Numerical | ~35 | Academic score (60–94) |
| 4 | Percentage in Software Engineering | Numerical | ~35 | Academic score (60–94) |
| 5 | Percentage in Computer Networks | Numerical | ~35 | Academic score (60–94) |
| 6 | Percentage in Electronics Subjects | Numerical | ~35 | Academic score (60–94) |
| 7 | Percentage in Computer Architecture | Numerical | ~35 | Academic score (60–94) |
| 8 | Percentage in Mathematics | Numerical | ~35 | Academic score (60–94) |
| 9 | Percentage in Communication skills | Numerical | ~35 | Academic score (60–94) |
| 10 | Hours working per day | Numerical | 9 | Range: 4–12 |
| 11 | Logical quotient rating | Numerical | 9 | Range: 1–9 |
| 12 | hackathons | Numerical | 7 | Range: 0–6 |
| 13 | coding skills rating | Numerical | 9 | Range: 1–9 |
| 14 | public speaking points | Numerical | 9 | Range: 1–9 |
| 15 | can work long time before system? | Binary | 2 | yes/no |
| 16 | self-learning capability? | Binary | 2 | yes/no |
| 17 | Extra-courses did | Binary | 2 | yes/no |
| 18 | certifications | Categorical | 9 | Type of certification |
| 19 | workshops | Categorical | 8 | Workshop domain |
| 20 | talenttests taken? | Binary | 2 | yes/no |
| 21 | olympiads | Binary | 2 | yes/no |
| 22 | reading and writing skills | Ordinal | 3 | poor/medium/excellent |
| 23 | memory capability score | Ordinal | 3 | poor/medium/excellent |
| 24 | Interested subjects | Categorical | 10 | Academic interest area |
| 25 | interested career area | Categorical | 6 | ⚠️ Potential leakage |
| 26 | Job/Higher Studies? | Binary | 2 | job/higherstudies |
| 27 | Type of company want to settle in? | Categorical | 10 | Company preference |
| 28 | Taken inputs from seniors or elders | Binary | 2 | yes/no |
| 29 | interested in games | Binary | 2 | yes/no |
| 30 | Interested Type of Books | Categorical | 31 | Book genre preference |
| 31 | Salary Range Expected | Binary | 2 | Work/salary priority |
| 32 | In a Realtionship? | Binary | 2 | ❌ EXCLUDED — not predictive |
| 33 | Gentle or Tuff behaviour? | Binary | 2 | gentle/stubborn |
| 34 | Management or Technical | Binary | 2 | Management/Technical |
| 35 | Salary/work | Binary | 2 | salary/work |
| 36 | hard/smart worker | Binary | 2 | hard worker/smart worker |
| 37 | worked in teams ever? | Binary | 2 | yes/no |
| 38 | Introvert | Binary | 2 | yes/no |
| **39** | **Suggested Job Role** | **Target** | **34** | **Prediction target** |

---

## 3. Target Class Distribution (34 Classes)

| # | Career Role | Count | % |
|---|---|---|---|
| 1 | Applications Developer | 551 | 2.76% |
| 2 | Business Intelligence Analyst | 540 | 2.70% |
| 3 | Business Systems Analyst | 582 | 2.91% |
| 4 | CRM Business Analyst | 584 | 2.92% |
| 5 | CRM Technical Developer | 567 | 2.84% |
| 6 | Data Architect | 564 | 2.82% |
| 7 | Database Administrator | 593 | 2.97% |
| 8 | Database Developer | 581 | 2.91% |
| 9 | Database Manager | 570 | 2.85% |
| 10 | Design & UX | 588 | 2.94% |
| 11 | E-Commerce Analyst | 546 | 2.73% |
| 12 | Information Security Analyst | 543 | 2.72% |
| 13 | Information Technology Auditor | 558 | 2.79% |
| 14 | Information Technology Manager | 591 | 2.96% |
| 15 | Mobile Applications Developer | 538 | 2.69% |
| 16 | Network Engineer | 621 | 3.11% |
| 17 | **Network Security Administrator** | **1,112** | **5.56%** |
| 18 | Network Security Engineer | 630 | 3.15% |
| 19 | Portal Administrator | 593 | 2.97% |
| 20 | Programmer Analyst | 529 | 2.65% |
| 21 | Project Manager | 602 | 3.01% |
| 22 | Quality Assurance Associate | 565 | 2.83% |
| 23 | Software Developer | 587 | 2.94% |
| 24 | Software Engineer | 590 | 2.95% |
| 25 | Software Quality Assurance (QA) / Testing | 571 | 2.86% |
| 26 | Software Systems Engineer | 575 | 2.88% |
| 27 | Solutions Architect | 578 | 2.89% |
| 28 | Systems Analyst | 550 | 2.75% |
| 29 | Systems Security Administrator | 562 | 2.81% |
| 30 | Technical Engineer | 557 | 2.79% |
| 31 | Technical Services/Help Desk/Tech Support | 558 | 2.79% |
| 32 | Technical Support | 565 | 2.83% |
| 33 | UX Designer | 589 | 2.95% |
| 34 | Web Developer | 570 | 2.85% |

> [!NOTE]
> The dataset is **near-balanced** across all 34 classes. `Network Security Administrator` has the highest count (1,112, ~5.56%) — approximately 2× the minimum class (Programmer Analyst: 529). This mild imbalance does not warrant aggressive resampling but class weights may be used during model training as a precaution.

---

## 4. Feature Type Analysis

### 4.1 Numerical Features (14 columns)
- **Academic subject percentages** (9 features): Range 60–94. Relatively narrow range suggesting pre-filtered or synthetic data.
- **Hours working per day**: Integer range 4–12. Normal distribution expected.
- **Logical quotient rating**: Integer 1–9.
- **hackathons**: Integer 0–6.
- **coding skills rating**: Integer 1–9.
- **public speaking points**: Integer 1–9.

> [!TIP]
> Academic percentages span only 60–94 (not 0–100). This may reflect a minimum academic filter — worth noting in the thesis limitations section. StandardScaler is recommended for normalization.

### 4.2 Binary Features (14 columns)
All encoded as `yes`/`no` or two-value strings. Will be converted to 0/1 using binary mapping.

| Feature | Values |
|---|---|
| can work long time before system? | yes / no |
| self-learning capability? | yes / no |
| Extra-courses did | yes / no |
| talenttests taken? | yes / no |
| olympiads | yes / no |
| Job/Higher Studies? | job / higherstudies |
| Taken inputs from seniors or elders | yes / no |
| interested in games | yes / no |
| Salary Range Expected | Work / salary |
| Gentle or Tuff behaviour? | gentle / stubborn |
| Management or Technical | Management / Technical |
| Salary/work | salary / work |
| hard/smart worker | hard worker / smart worker |
| worked in teams ever? | yes / no |
| Introvert | yes / no |

### 4.3 Ordinal Features (2 columns)
Ordered categories — will be encoded with ordinal integers (0=poor, 1=medium, 2=excellent):
- `reading and writing skills`: poor / medium / excellent
- `memory capability score`: poor / medium / excellent

### 4.4 Multi-class Categorical Features (6 columns)
Will be encoded using **OneHotEncoder** (or **OrdinalEncoder** where high cardinality warrants it):
- `certifications` — 9 unique values
- `workshops` — 8 unique values
- `Interested subjects` — 10 unique values
- `interested career area` — 6 unique values (**⚠️ leakage risk — see below**)
- `Type of company want to settle in?` — 10 unique values
- `Interested Type of Books` — 31 unique values (high cardinality)

---

## 5. Data Quality Findings

### 5.1 Missing Values
No missing values detected in any of the 39 columns. The dataset is complete.

### 5.2 Duplicate Records
No exact duplicate rows detected.

### 5.3 Typographical Errors (Column Names)
The following column name typos exist in the original dataset. They are **preserved as-is** to match the original file:
- `"Acedamic percentage in Operating Systems"` — should be "Academic"
- `"In a Realtionship?"` — should be "Relationship"
- `"interested career area "` — has a trailing space in the original header

### 5.4 Outlier Analysis
- Academic percentages are bounded at 60–94 — no outliers possible outside this range.
- Rating scales (1–9) are bounded — outliers unlikely.
- `Hours working per day` (4–12): reasonable range, no outliers detected.
- `hackathons` (0–6): discrete, bounded, no outliers detected.

---

## 6. ⚠️ Data Leakage Investigation

### HIGH RISK: `interested career area`
This feature has only **6 unique values**: Business process analyst, cloud computing, developer, security, system developer, testing.

These 6 values broadly correspond to clusters of the 34 target career roles. For example:
- `security` → Security Administrator, Security Engineer, Information Security Analyst
- `developer` → Software Developer, Web Developer, Mobile Developer
- `Business process analyst` → Business Intelligence Analyst, CRM Business Analyst, etc.

**Verdict**: This feature **partially encodes the target** and represents a form of **target leakage**. Using it in training would artificially inflate model accuracy and invalidate generalization claims.

**Decision**: Include `interested career area` in the full dataset for transparency, but it will be treated as an **optional/excluded feature** in the primary model training pipeline. A separate ablation study will measure its impact.

### MEDIUM RISK: `Salary Range Expected` vs `Salary/work`
Both columns relate to salary preference. `Salary Range Expected` stores "Work"/"salary" and `Salary/work` stores "salary"/"work" — essentially the **same information with different encoding and capitalization**. One will be dropped to avoid redundancy.

### LOW RISK: `Job/Higher Studies?`
Not directly related to the specific job role predicted but encodes a broad preference. Retained with awareness.

---

## 7. Recommended Features for Model Training

### Features to EXCLUDE
| Column | Reason |
|---|---|
| `Suggested Job Role` | Target variable |
| `In a Realtionship?` | Not career-relevant; privacy concern |
| `Salary Range Expected` | Duplicate of `Salary/work` |
| `interested career area` | High leakage risk — excluded from primary model |

### Features to INCLUDE (34 input features after exclusions)
All remaining 34 features after removing the 4 columns above.

---

## 8. Dataset Limitations

> [!WARNING]
> The following limitations must be acknowledged in the academic thesis:

1. **Unknown provenance**: The dataset's collection methodology, geographic origin, and time period are unknown.
2. **Likely synthetic**: The near-perfect balance and clean structure suggest this dataset may be synthetically generated or heavily pre-processed.
3. **Academic subject scope**: Subjects are limited to Computer Science/IT disciplines. The system cannot generalize to students from other domains (Arts, Medicine, Business, etc.) without retraining.
4. **Academic score range**: Scores range 60–94 only, suggesting either pre-filtered data or rating scale artifacts.
5. **No demographic data**: Age, gender, socioeconomic background are absent, which limits demographic bias analysis.
6. **Career classes are IT-centric**: All 34 predicted roles are in the IT/software/computing domain.
7. **Model predictions ≠ real career suitability**: The system provides statistical estimates based on patterns in this dataset. It does not account for real-world factors like job markets, regional availability, or personal circumstances.
8. **No external validation**: Performance metrics are computed on held-out test data from the same dataset — external validation on a truly independent dataset was not possible.

---

## 9. Visualizations Generated

| File | Description |
|---|---|
| `reports/figures/01_target_distribution.png` | Bar chart of all 34 career class frequencies |
| `reports/figures/02_numerical_distributions.png` | Histograms of all 14 numerical features |
| `reports/figures/03_correlation_heatmap.png` | Correlation matrix of numerical features |
| `reports/figures/04_categorical_distributions.png` | Value frequency charts for categorical features |
| `reports/figures/05_boxplots_numerical_vs_target.png` | Box plots: numerical feature by career (top 10) |

---

## 10. Output Files

| File | Description |
|---|---|
| `reports/eda_summary.json` | Complete EDA summary in machine-readable format |
| `reports/target_classes.json` | Sorted list of all 34 career categories |
| `reports/feature_metadata.json` | Feature type classification (numerical/categorical) |
| `reports/numerical_stats.csv` | Statistical summary of numerical features |
| `reports/categorical_summary.csv` | Categorical feature value frequencies |

---

## 11. Research Methodology Implications

Based on Phase 1 findings, the following methodology decisions have been made for subsequent phases:

1. **Preprocessing**: Use `StandardScaler` for numerical features; `OneHotEncoder` for multi-class categoricals; binary mapping for yes/no features.
2. **Train/Val/Test Split**: 70/15/15 stratified split to maintain class proportions.
3. **Class Weighting**: Apply mild class weights during ANN training due to `Network Security Administrator` imbalance (5.56% vs 2.65% minimum).
4. **Leakage Mitigation**: Exclude `interested career area` from primary model; conduct ablation study.
5. **Feature Elimination**: Remove `In a Realtionship?` and duplicate `Salary Range Expected`.
6. **Target Encoding**: Use `LabelEncoder` to convert 34 career class strings to integers.

---

*Report generated by Phase 1 EDA pipeline — `scripts/phase1_eda.py`*
*Original dataset preserved at: `data/raw/career_pred.csv`*

