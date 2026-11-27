"""
Phase 5: Explainable AI (XAI) using SHAP
AI-Based Career Counseling and Recommendation System

Generates global feature importance and local prediction explanations.
Uses SHAP (SHapley Additive exPlanations) on the trained ANN model.

NOTE: Correlations and feature importance values indicate statistical
associations in the training dataset. They do NOT imply causation.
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
import warnings
warnings.filterwarnings('ignore')

# ─────────────────────────── PATHS ───────────────────────────
BASE_DIR  = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROC_DIR  = os.path.join(BASE_DIR, 'data',    'processed')
MODEL_DIR = os.path.join(BASE_DIR, 'models',  'saved')
FIG_DIR   = os.path.join(BASE_DIR, 'reports', 'figures')
REPORT_DIR= os.path.join(BASE_DIR, 'reports')
os.makedirs(FIG_DIR, exist_ok=True)


def load_artifacts():
    """Load model, preprocessed data, and metadata."""
    import tensorflow as tf

    model_path = os.path.join(MODEL_DIR, 'ann_career_model.keras')
    model      = tf.keras.models.load_model(model_path)

    X_train = np.load(os.path.join(PROC_DIR, 'X_train.npy'))
    X_test  = np.load(os.path.join(PROC_DIR, 'X_test.npy'))
    y_test  = np.load(os.path.join(PROC_DIR, 'y_test.npy'))

    with open(os.path.join(MODEL_DIR, 'preprocessing_metadata.json')) as f:
        meta = json.load(f)

    return model, X_train, X_test, y_test, meta


def compute_shap_values(model, X_train, X_test, n_background: int = 200, n_explain: int = 500):
    """
    Compute SHAP values using KernelExplainer (model-agnostic).
    For large feature spaces, uses a background sample.
    """
    try:
        import shap
    except ImportError:
        print("SHAP not installed. Run: pip install shap")
        return None, None

    print(f"  Using {n_background} background samples for SHAP explainer...")
    # Subsample background for efficiency
    idx_bg = np.random.choice(len(X_train), n_background, replace=False)
    background = X_train[idx_bg]

    # Use DeepExplainer for TF/Keras models (faster than KernelExplainer)
    try:
        explainer = shap.DeepExplainer(model, background)
        idx_exp   = np.random.choice(len(X_test), min(n_explain, len(X_test)), replace=False)
        X_explain = X_test[idx_exp]
        shap_vals = explainer.shap_values(X_explain)
        print(f"  SHAP values computed (DeepExplainer) for {len(X_explain)} samples.")
    except Exception as e:
        print(f"  DeepExplainer failed ({e}), falling back to KernelExplainer (slower)...")
        # Wrap model predict for KernelExplainer
        def predict_fn(x):
            return model.predict(x, verbose=0)

        explainer = shap.KernelExplainer(predict_fn, background)
        idx_exp   = np.random.choice(len(X_test), min(100, len(X_test)), replace=False)
        X_explain = X_test[idx_exp]
        shap_vals = explainer.shap_values(X_explain)
        print(f"  SHAP values computed (KernelExplainer) for {len(X_explain)} samples.")

    return explainer, shap_vals, X_explain


def compute_feature_importance_fallback(model, X_test, feature_names: list) -> dict:
    """
    If SHAP is unavailable, compute permutation-based feature importance.
    Less precise than SHAP but model-agnostic.
    """
    from sklearn.metrics import accuracy_score
    import tensorflow as tf

    y_pred_base = np.argmax(model.predict(X_test, verbose=0), axis=1)
    base_acc    = accuracy_score(np.load(os.path.join(PROC_DIR, 'y_test.npy')), y_pred_base)

    importance = {}
    for i, feat in enumerate(feature_names):
        X_perm        = X_test.copy()
        X_perm[:, i]  = np.random.permutation(X_perm[:, i])
        y_perm        = np.argmax(model.predict(X_perm, verbose=0), axis=1)
        perm_acc      = accuracy_score(np.load(os.path.join(PROC_DIR, 'y_test.npy')), y_perm)
        importance[feat] = float(base_acc - perm_acc)

    return importance


def plot_shap_summary(shap_vals, X_explain, feature_names: list,
                      label_map: dict, top_n: int = 20):
    """Global SHAP summary plot — mean absolute SHAP values across all classes."""
    try:
        import shap
    except ImportError:
        return

    # Average across all output classes
    if isinstance(shap_vals, list):
        mean_shap = np.mean([np.abs(sv) for sv in shap_vals], axis=0)
    else:
        mean_shap = np.abs(shap_vals)

    global_importance = mean_shap.mean(axis=0)

    # Top N features
    top_idx   = np.argsort(global_importance)[::-1][:top_n]
    top_names = [feature_names[i] if i < len(feature_names) else f'feat_{i}' for i in top_idx]
    top_vals  = global_importance[top_idx]

    fig, ax = plt.subplots(figsize=(10, 8))
    colors = plt.cm.RdYlGn(np.linspace(0.2, 0.9, top_n))
    bars = ax.barh(range(top_n), top_vals[::-1], color=colors)
    ax.set_yticks(range(top_n))
    ax.set_yticklabels(top_names[::-1], fontsize=9)
    ax.set_xlabel('Mean |SHAP value| (average impact on model output)', fontsize=10)
    ax.set_title(f'Global Feature Importance (Top {top_n} — SHAP)',
                 fontsize=12, fontweight='bold')
    ax.text(0.98, 0.02, '* SHAP values indicate statistical association, not causation.',
            transform=ax.transAxes, fontsize=7, ha='right', color='gray')
    plt.tight_layout()
    path = os.path.join(FIG_DIR, '12_shap_global_importance.png')
    plt.savefig(path, dpi=150, bbox_inches='tight')
    print(f"  -> Saved: {path}")
    plt.close()

    # Save to JSON
    importance_dict = {
        name: float(val)
        for name, val in zip(top_names, top_vals)
    }
    with open(os.path.join(REPORT_DIR, 'shap_global_importance.json'), 'w') as f:
        json.dump(importance_dict, f, indent=2)


def explain_single_prediction(model, X_sample: np.ndarray, feature_names: list,
                               label_map: dict, shap_vals=None, sample_idx: int = 0):
    """
    Explain a single prediction — which features drove the top career recommendation.

    Returns a structured explanation dict understandable to a student.
    """
    proba      = model.predict(X_sample.reshape(1, -1), verbose=0)[0]
    top_class  = int(np.argmax(proba))
    career     = label_map[str(top_class)]
    confidence = float(proba[top_class])

    explanation = {
        'predicted_career': career,
        'confidence':       confidence,
        'disclaimer':       'Confidence score is a model estimate, not a guarantee of career suitability.',
        'feature_contributions': []
    }

    if shap_vals is not None and isinstance(shap_vals, list):
        class_shap = shap_vals[top_class]
        if sample_idx < len(class_shap):
            feat_contribs = class_shap[sample_idx]
            top_pos_idx = np.argsort(feat_contribs)[::-1][:5]
            top_neg_idx = np.argsort(feat_contribs)[:5]
            for idx in top_pos_idx:
                name = feature_names[idx] if idx < len(feature_names) else f'feat_{idx}'
                explanation['feature_contributions'].append({
                    'feature':  name,
                    'shap_val': float(feat_contribs[idx]),
                    'effect':   'positive'
                })
            for idx in top_neg_idx:
                name = feature_names[idx] if idx < len(feature_names) else f'feat_{idx}'
                explanation['feature_contributions'].append({
                    'feature':  name,
                    'shap_val': float(feat_contribs[idx]),
                    'effect':   'negative'
                })

    return explanation


def run_xai():
    """Main Phase 5 entry point."""
    print("=" * 70)
    print("PHASE 5 — EXPLAINABLE AI (XAI)")
    print("=" * 70)

    model, X_train, X_test, y_test, meta = load_artifacts()
    feature_names = meta.get('feature_names', [f'feat_{i}' for i in range(X_train.shape[1])])
    label_map     = meta['label_map']

    print(f"  Features : {len(feature_names)}")
    print(f"  Test set : {X_test.shape[0]} samples")

    # Try SHAP
    try:
        import shap
        result = compute_shap_values(model, X_train, X_test)
        if result[0] is not None:
            explainer, shap_vals, X_explain = result
            plot_shap_summary(shap_vals, X_explain, feature_names, label_map)

            # Local explanation for first test sample
            local_exp = explain_single_prediction(
                model, X_test[0], feature_names, label_map,
                shap_vals=shap_vals, sample_idx=0
            )
            print(f"\n  Local Explanation (sample 0):")
            print(f"    Career   : {local_exp['predicted_career']}")
            print(f"    Score    : {local_exp['confidence']*100:.2f}%")
            print(f"    Top +ve features:", [c['feature'] for c in local_exp['feature_contributions'] if c['effect']=='positive'])

            with open(os.path.join(REPORT_DIR, 'local_explanation_sample.json'), 'w') as f:
                json.dump(local_exp, f, indent=2)

    except ImportError:
        print("  SHAP not found. Run: pip install shap")
        print("  Falling back to permutation importance...")
        importance = compute_feature_importance_fallback(model, X_test, feature_names)
        sorted_imp = sorted(importance.items(), key=lambda x: abs(x[1]), reverse=True)[:20]
        print("  Top 20 features by permutation importance:")
        for feat, imp in sorted_imp:
            print(f"    {feat:<55} {imp:.6f}")

    print("\n" + "=" * 70)
    print("PHASE 5 COMPLETE.")
    print("=" * 70)


if __name__ == '__main__':
    run_xai()

