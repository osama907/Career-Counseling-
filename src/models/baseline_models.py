"""
Phase 3: Machine Learning Baseline Experiments
AI-Based Career Counseling and Recommendation System

Trains 5 baseline classifiers using the same preprocessed data.
Generates comparative evaluation table and visualization.
"""

import os
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
import json
import pickle
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

from sklearn.linear_model  import LogisticRegression
from sklearn.tree          import DecisionTreeClassifier
from sklearn.ensemble      import RandomForestClassifier
from sklearn.metrics       import (
    accuracy_score, precision_score, recall_score,
    f1_score, classification_report, confusion_matrix
)

# ─────────────────────────── PATHS ───────────────────────────
BASE_DIR  = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROC_DIR  = os.path.join(BASE_DIR, 'data',    'processed')
MODEL_DIR = os.path.join(BASE_DIR, 'models',  'saved')
FIG_DIR   = os.path.join(BASE_DIR, 'reports', 'figures')
REPORT_DIR= os.path.join(BASE_DIR, 'reports')
os.makedirs(FIG_DIR, exist_ok=True)


def load_data():
    X_train = np.load(os.path.join(PROC_DIR, 'X_train.npy'))
    X_val   = np.load(os.path.join(PROC_DIR, 'X_val.npy'))
    X_test  = np.load(os.path.join(PROC_DIR, 'X_test.npy'))
    y_train = np.load(os.path.join(PROC_DIR, 'y_train.npy'))
    y_val   = np.load(os.path.join(PROC_DIR, 'y_val.npy'))
    y_test  = np.load(os.path.join(PROC_DIR, 'y_test.npy'))
    with open(os.path.join(MODEL_DIR, 'preprocessing_metadata.json')) as f:
        meta = json.load(f)
    # Combine train+val for baseline models (no early stopping needed)
    X_trainval = np.vstack([X_train, X_val])
    y_trainval = np.concatenate([y_train, y_val])
    return X_trainval, X_test, y_trainval, y_test, meta


def evaluate(name, model, X_test, y_test):
    y_pred = model.predict(X_test)
    return {
        'model':          name,
        'accuracy':       float(accuracy_score(y_test, y_pred)),
        'precision_mac':  float(precision_score(y_test, y_pred, average='macro',    zero_division=0)),
        'recall_macro':   float(recall_score(y_test,   y_pred, average='macro',    zero_division=0)),
        'f1_macro':       float(f1_score(y_test,       y_pred, average='macro',    zero_division=0)),
        'f1_weighted':    float(f1_score(y_test,       y_pred, average='weighted', zero_division=0)),
        'y_pred':         y_pred.tolist(),
    }


def run_baselines():
    print("=" * 70)
    print("PHASE 3 — BASELINE ML EXPERIMENTS")
    print("=" * 70)

    X_trainval, X_test, y_trainval, y_test, meta = load_data()

    models = {
        'Logistic Regression': LogisticRegression(
            max_iter=1000, C=1.0, solver='lbfgs',
            random_state=42
        ),
        'Decision Tree': DecisionTreeClassifier(
            max_depth=20, min_samples_split=5,
            class_weight='balanced', random_state=42
        ),
        'Random Forest': RandomForestClassifier(
            n_estimators=200, max_depth=None, min_samples_split=5,
            class_weight='balanced', random_state=42, n_jobs=-1
        ),
    }

    # XGBoost (optional — installed separately)
    try:
        from xgboost import XGBClassifier
        models['XGBoost'] = XGBClassifier(
            n_estimators=200, max_depth=6, learning_rate=0.1,
            use_label_encoder=False, eval_metric='mlogloss',
            random_state=42, n_jobs=-1, verbosity=0
        )
        print("  XGBoost detected — will be included.")
    except ImportError:
        print("  XGBoost not installed — skipping. Run: pip install xgboost")

    results = []
    for name, clf in models.items():
        print(f"\n  Training: {name} ...")
        clf.fit(X_trainval, y_trainval)
        metrics = evaluate(name, clf, X_test, y_test)
        results.append(metrics)
        print(f"    Accuracy: {metrics['accuracy']:.4f}  |  F1 (macro): {metrics['f1_macro']:.4f}")

        # Save model
        with open(os.path.join(MODEL_DIR, f'{name.replace(" ","_").lower()}.pkl'), 'wb') as f:
            pickle.dump(clf, f)

    # Save results (without y_pred arrays)
    results_clean = [{k: v for k, v in r.items() if k != 'y_pred'} for r in results]
    with open(os.path.join(REPORT_DIR, 'baseline_results.json'), 'w') as f:
        json.dump(results_clean, f, indent=2)

    # Comparison table
    print("\n\n=== BASELINE COMPARISON TABLE ===")
    print(f"{'Model':<28} {'Accuracy':>10} {'Precision':>10} {'Recall':>10} {'F1-Macro':>10} {'F1-Weighted':>12}")
    print("-" * 80)
    for r in results:
        print(f"{r['model']:<28} {r['accuracy']:>10.4f} {r['precision_mac']:>10.4f} "
              f"{r['recall_macro']:>10.4f} {r['f1_macro']:>10.4f} {r['f1_weighted']:>12.4f}")

    # Visualization
    _plot_comparison(results)

    print("\n" + "=" * 70)
    print("PHASE 3 COMPLETE.")
    print("=" * 70)
    return results


def _plot_comparison(results: list):
    names   = [r['model'] for r in results]
    metrics = ['accuracy', 'f1_macro', 'f1_weighted']
    labels  = ['Accuracy', 'F1 Macro', 'F1 Weighted']
    colors  = ['steelblue', 'coral', 'seagreen']

    x = np.arange(len(names))
    width = 0.25

    fig, ax = plt.subplots(figsize=(12, 6))
    for i, (metric, label, color) in enumerate(zip(metrics, labels, colors)):
        vals = [r[metric] for r in results]
        bars = ax.bar(x + i * width, vals, width, label=label, color=color, alpha=0.85)
        for bar in bars:
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.005,
                    f'{bar.get_height():.3f}', ha='center', va='bottom', fontsize=8)

    ax.set_xticks(x + width)
    ax.set_xticklabels(names, rotation=15, ha='right', fontsize=10)
    ax.set_ylim(0, 1.1)
    ax.set_ylabel('Score')
    ax.set_title('Baseline Model Comparison', fontsize=13, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    path = os.path.join(FIG_DIR, '06_baseline_comparison.png')
    plt.savefig(path, dpi=150, bbox_inches='tight')
    print(f"\n  -> Saved: {path}")
    plt.close()


if __name__ == '__main__':
    run_baselines()

