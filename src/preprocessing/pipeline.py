"""
Phase 2: Data Preprocessing Pipeline
AI-Based Career Counseling and Recommendation System

Builds a reproducible, leakage-free preprocessing pipeline.
Pipeline is fitted only on training data and serialized for inference.
"""

import pandas as pd
import numpy as np
import os
import json
import pickle
import warnings
warnings.filterwarnings('ignore')

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import (
    StandardScaler, LabelEncoder, OneHotEncoder, OrdinalEncoder
)
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.utils.class_weight import compute_class_weight

# ─────────────────────────── PATHS ───────────────────────────
BASE_DIR    = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_PATH    = os.path.join(BASE_DIR, 'data', 'raw',       'career_pred.csv')
PROC_DIR    = os.path.join(BASE_DIR, 'data', 'processed')
MODEL_DIR   = os.path.join(BASE_DIR, 'models', 'saved')
CONFIG_PATH = os.path.join(BASE_DIR, 'config', 'dataset_config.json')
REPORT_DIR  = os.path.join(BASE_DIR, 'reports')
os.makedirs(PROC_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)

# ─────────────────────── COLUMN DEFINITIONS ──────────────────
TARGET_COL = 'Suggested Job Role'

# Columns to drop entirely
DROP_COLS = [
    'In a Realtionship?',      # Privacy / irrelevant
    'Salary Range Expected',   # Duplicate of Salary/work
    'interested career area ', # Leakage risk — excluded from primary model
]

NUMERICAL_COLS = [
    'Acedamic percentage in Operating Systems',
    'percentage in Algorithms',
    'Percentage in Programming Concepts',
    'Percentage in Software Engineering',
    'Percentage in Computer Networks',
    'Percentage in Electronics Subjects',
    'Percentage in Computer Architecture',
    'Percentage in Mathematics',
    'Percentage in Communication skills',
    'Hours working per day',
    'Logical quotient rating',
    'hackathons',
    'coding skills rating',
    'public speaking points',
]

BINARY_YESNO_COLS = [
    'can work long time before system?',
    'self-learning capability?',
    'Extra-courses did',
    'talenttests taken?',
    'olympiads',
    'Taken inputs from seniors or elders',
    'interested in games',
    'worked in teams ever?',
    'Introvert',
]

BINARY_OTHER_COLS = [
    'Job/Higher Studies?',
    'Gentle or Tuff behaviour?',
    'Management or Technical',
    'Salary/work',
    'hard/smart worker',
]

ORDINAL_COLS = [
    'reading and writing skills',
    'memory capability score',
]

CATEGORICAL_COLS = [
    'certifications',
    'workshops',
    'Interested subjects',
    'Type of company want to settle in?',
    'Interested Type of Books',
]

ORDINAL_CATEGORIES = [['poor', 'medium', 'excellent']] * len(ORDINAL_COLS)

# Binary encoding maps
BINARY_YESNO_MAP = {'yes': 1, 'no': 0}

BINARY_OTHER_MAPS = {
    'Job/Higher Studies?':      {'job': 0, 'higherstudies': 1},
    'Gentle or Tuff behaviour?':{'gentle': 0, 'stubborn': 1},
    'Management or Technical':  {'Management': 0, 'Technical': 1},
    'Salary/work':              {'salary': 0, 'work': 1},
    'hard/smart worker':        {'hard worker': 0, 'smart worker': 1},
}


# ═══════════════════════════════════════════════════════════════
# STEP 1 – Load Dataset
# ═══════════════════════════════════════════════════════════════
def load_dataset(path: str) -> pd.DataFrame:
    """Load dataset without modifying original file."""
    print(f"[1] Loading dataset: {path}")
    df = pd.read_csv(path)
    # Strip whitespace from column names (fixes 'interested career area ')
    df.columns = df.columns.str.strip()
    print(f"    Shape: {df.shape}")
    return df


# ═══════════════════════════════════════════════════════════════
# STEP 2 – Binary Feature Encoding
# ═══════════════════════════════════════════════════════════════
def encode_binary_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Encode binary yes/no features and other binary features to 0/1.
    Performed before pipeline to keep pipeline clean.
    """
    df = df.copy()

    # Normalize yes/no columns
    for col in BINARY_YESNO_COLS:
        if col in df.columns:
            df[col] = df[col].str.strip().str.lower().map(BINARY_YESNO_MAP)

    # Normalize other binary columns
    for col, mapping in BINARY_OTHER_MAPS.items():
        if col in df.columns:
            df[col] = df[col].str.strip().map(mapping)

    return df


# ═══════════════════════════════════════════════════════════════
# STEP 3 – Remove Excluded Columns
# ═══════════════════════════════════════════════════════════════
def remove_excluded_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Drop columns identified as irrelevant or leakage risks."""
    # Strip column names after loading to handle trailing spaces
    actual_drop = [c for c in DROP_COLS if c.strip() in df.columns]
    df = df.drop(columns=actual_drop, errors='ignore')
    print(f"[3] Dropped columns: {actual_drop}")
    print(f"    Remaining columns: {df.shape[1]}")
    return df


# ═══════════════════════════════════════════════════════════════
# STEP 4 – Encode Target
# ═══════════════════════════════════════════════════════════════
def encode_target(df: pd.DataFrame):
    """
    Encode target column to integer labels.
    Returns modified df, label_encoder, and label mapping.
    """
    le = LabelEncoder()
    df = df.copy()
    df['target_encoded'] = le.fit_transform(df[TARGET_COL])
    classes = le.classes_.tolist()
    label_map = {str(i): cls for i, cls in enumerate(classes)}
    print(f"[4] Target encoded. Classes: {len(classes)}")
    return df, le, label_map


# ═══════════════════════════════════════════════════════════════
# STEP 5 – Train / Validation / Test Split
# ═══════════════════════════════════════════════════════════════
def split_dataset(df: pd.DataFrame, target_col: str = 'target_encoded'):
    """Stratified 70/15/15 split."""
    X = df.drop(columns=[TARGET_COL, 'target_encoded'])
    y = df[target_col].values

    X_train, X_temp, y_train, y_temp = train_test_split(
        X, y, test_size=0.30, random_state=42, stratify=y
    )
    X_val, X_test, y_val, y_test = train_test_split(
        X_temp, y_temp, test_size=0.50, random_state=42, stratify=y_temp
    )

    print(f"[5] Data split:")
    print(f"    Train : {X_train.shape[0]} samples ({X_train.shape[0]/len(df)*100:.1f}%)")
    print(f"    Val   : {X_val.shape[0]} samples ({X_val.shape[0]/len(df)*100:.1f}%)")
    print(f"    Test  : {X_test.shape[0]} samples ({X_test.shape[0]/len(df)*100:.1f}%)")

    return X_train, X_val, X_test, y_train, y_val, y_test


# ═══════════════════════════════════════════════════════════════
# STEP 6 – Build Preprocessing Pipeline
# ═══════════════════════════════════════════════════════════════
def build_pipeline(X_train: pd.DataFrame) -> ColumnTransformer:
    """
    Build and fit sklearn ColumnTransformer on training data only.
    Binary features are already encoded before this step.
    """
    # Only keep columns actually present in the dataframe
    num_present  = [c for c in NUMERICAL_COLS if c in X_train.columns]
    ord_present  = [c for c in ORDINAL_COLS   if c in X_train.columns]
    cat_present  = [c for c in CATEGORICAL_COLS if c in X_train.columns]
    bin_yn_pres  = [c for c in BINARY_YESNO_COLS if c in X_train.columns]
    bin_ot_pres  = [c for c in BINARY_OTHER_COLS if c in X_train.columns]

    # Passthrough binary (already 0/1 encoded)
    passthrough_cols = bin_yn_pres + bin_ot_pres

    # Ordinal categories — only for present columns
    ord_cats = [ORDINAL_CATEGORIES[i]
                for i, c in enumerate(ORDINAL_COLS) if c in X_train.columns]

    transformers = []

    if num_present:
        transformers.append(('num', StandardScaler(), num_present))

    if ord_present:
        transformers.append((
            'ord',
            OrdinalEncoder(categories=ord_cats,
                           handle_unknown='use_encoded_value',
                           unknown_value=-1),
            ord_present
        ))

    if cat_present:
        transformers.append((
            'cat',
            OneHotEncoder(handle_unknown='ignore', sparse_output=False),
            cat_present
        ))

    if passthrough_cols:
        transformers.append(('bin', 'passthrough', passthrough_cols))

    preprocessor = ColumnTransformer(
        transformers=transformers,
        remainder='drop'
    )

    print(f"[6] Fitting preprocessing pipeline on training data...")
    preprocessor.fit(X_train)
    print(f"    Numerical features   : {len(num_present)}")
    print(f"    Ordinal features     : {len(ord_present)}")
    print(f"    Categorical features : {len(cat_present)}")
    print(f"    Binary passthrough   : {len(passthrough_cols)}")

    return preprocessor


# ═══════════════════════════════════════════════════════════════
# STEP 7 – Apply Transformations
# ═══════════════════════════════════════════════════════════════
def transform_data(preprocessor: ColumnTransformer,
                   X_train, X_val, X_test):
    """Apply fitted pipeline to all splits."""
    X_train_t = preprocessor.transform(X_train)
    X_val_t   = preprocessor.transform(X_val)
    X_test_t  = preprocessor.transform(X_test)

    print(f"[7] Transformed feature dimensions: {X_train_t.shape[1]}")
    return X_train_t, X_val_t, X_test_t


# ═══════════════════════════════════════════════════════════════
# STEP 8 – Compute Class Weights
# ═══════════════════════════════════════════════════════════════
def compute_weights(y_train: np.ndarray) -> dict:
    """Compute class weights for imbalanced classes."""
    classes = np.unique(y_train)
    weights = compute_class_weight('balanced', classes=classes, y=y_train)
    class_weight_dict = {int(c): float(w) for c, w in zip(classes, weights)}
    return class_weight_dict


# ═══════════════════════════════════════════════════════════════
# STEP 9 – Save Artifacts
# ═══════════════════════════════════════════════════════════════
def save_artifacts(preprocessor, label_encoder, label_map,
                   X_train_t, X_val_t, X_test_t,
                   y_train, y_val, y_test,
                   class_weights, feature_names):
    """Save all pipeline artifacts and processed datasets."""

    # Save preprocessor
    pp_path = os.path.join(MODEL_DIR, 'preprocessor.pkl')
    with open(pp_path, 'wb') as f:
        pickle.dump(preprocessor, f)

    # Save label encoder
    le_path = os.path.join(MODEL_DIR, 'label_encoder.pkl')
    with open(le_path, 'wb') as f:
        pickle.dump(label_encoder, f)

    # Save numpy arrays
    np.save(os.path.join(PROC_DIR, 'X_train.npy'), X_train_t)
    np.save(os.path.join(PROC_DIR, 'X_val.npy'),   X_val_t)
    np.save(os.path.join(PROC_DIR, 'X_test.npy'),  X_test_t)
    np.save(os.path.join(PROC_DIR, 'y_train.npy'), y_train)
    np.save(os.path.join(PROC_DIR, 'y_val.npy'),   y_val)
    np.save(os.path.join(PROC_DIR, 'y_test.npy'),  y_test)

    # Save metadata
    meta = {
        'label_map':          label_map,
        'n_classes':          len(label_map),
        'n_features':         X_train_t.shape[1],
        'train_samples':      int(X_train_t.shape[0]),
        'val_samples':        int(X_val_t.shape[0]),
        'test_samples':       int(X_test_t.shape[0]),
        'class_weights':      class_weights,
        'feature_names':      feature_names,
    }
    with open(os.path.join(MODEL_DIR, 'preprocessing_metadata.json'), 'w') as f:
        json.dump(meta, f, indent=2)

    print(f"\n[9] Artifacts saved:")
    print(f"    {pp_path}")
    print(f"    {le_path}")
    print(f"    data/processed/ — X_train, X_val, X_test, y_train, y_val, y_test")
    print(f"    models/saved/preprocessing_metadata.json")


# ═══════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════
def run_preprocessing():
    print("=" * 70)
    print("PHASE 2 — DATA PREPROCESSING PIPELINE")
    print("=" * 70)

    # 1. Load
    df = load_dataset(RAW_PATH)

    # 2. Encode binary features (before split to avoid complexity)
    print("\n[2] Encoding binary features...")
    df = encode_binary_features(df)

    # 3. Remove excluded columns
    df = remove_excluded_columns(df)

    # 4. Encode target
    df, le, label_map = encode_target(df)

    # 5. Split
    X_train, X_val, X_test, y_train, y_val, y_test = split_dataset(df)

    # 6. Build pipeline (fit on training only)
    preprocessor = build_pipeline(X_train)

    # 7. Transform
    X_train_t, X_val_t, X_test_t = transform_data(preprocessor, X_train, X_val, X_test)

    # 8. Class weights
    cw = compute_weights(y_train)
    print(f"\n[8] Class weight range: {min(cw.values()):.4f} – {max(cw.values()):.4f}")

    # 9. Get feature names from pipeline
    feature_names = []
    for name, transformer, cols in preprocessor.transformers_:
        if name == 'num':
            feature_names.extend(cols)
        elif name == 'ord':
            feature_names.extend(cols)
        elif name == 'cat':
            try:
                ohe_names = transformer.get_feature_names_out(cols).tolist()
                feature_names.extend(ohe_names)
            except Exception:
                feature_names.extend(cols)
        elif name == 'bin':
            feature_names.extend(cols)

    # 10. Save
    save_artifacts(preprocessor, le, label_map,
                   X_train_t, X_val_t, X_test_t,
                   y_train, y_val, y_test,
                   cw, feature_names)

    print("\n" + "=" * 70)
    print("PHASE 2 COMPLETE — Preprocessing pipeline built and saved.")
    print("=" * 70)
    print(f"  Input features after preprocessing : {X_train_t.shape[1]}")
    print(f"  Output classes                     : {len(label_map)}")
    return preprocessor, le, label_map, X_train_t, X_val_t, X_test_t, y_train, y_val, y_test


if __name__ == '__main__':
    run_preprocessing()

