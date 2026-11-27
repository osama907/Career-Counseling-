"""
Unit Test: ANN Career Prediction Model & Inference Service
"""

import os
import sys
import json
import pickle
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, 'src'))

def test_ann_model_artifacts():
    model_dir = os.path.join(BASE_DIR, 'models', 'saved')
    meta_path = os.path.join(model_dir, 'preprocessing_metadata.json')
    assert os.path.exists(meta_path), "Metadata JSON missing"

    with open(meta_path) as f:
        meta = json.load(f)

    assert meta['n_classes'] == 34, f"Expected 34 classes, got {meta['n_classes']}"
    assert meta['n_features'] == 98, f"Expected 98 features, got {meta['n_features']}"

    # Verify model artifact exists
    keras_path = os.path.join(model_dir, 'ann_career_model.keras')
    pkl_path   = os.path.join(model_dir, 'ann_career_model.pkl')
    assert os.path.exists(keras_path) or os.path.exists(pkl_path), "No trained model found"

def test_top5_prediction_structure():
    proc_dir  = os.path.join(BASE_DIR, 'data', 'processed')
    model_dir = os.path.join(BASE_DIR, 'models', 'saved')

    X_test = np.load(os.path.join(proc_dir, 'X_test.npy'))
    with open(os.path.join(model_dir, 'preprocessing_metadata.json')) as f:
        meta = json.load(f)

    # Load model
    keras_path = os.path.join(model_dir, 'ann_career_model.keras')
    if os.path.exists(keras_path):
        import tensorflow as tf
        model = tf.keras.models.load_model(keras_path)
        proba = model.predict(X_test[:1], verbose=0)[0]
    else:
        with open(os.path.join(model_dir, 'ann_career_model.pkl'), 'rb') as f:
            model = pickle.load(f)
        proba = model.predict_proba(X_test[:1])[0]

    assert len(proba) == 34, f"Expected 34 probabilities, got {len(proba)}"
    assert np.isclose(np.sum(proba), 1.0, atol=1e-2), "Probabilities should sum to 1.0"

    top5_idx = np.argsort(proba)[::-1][:5]
    assert len(top5_idx) == 5
    top_career = meta['label_map'][str(top5_idx[0])]
    assert isinstance(top_career, str) and len(top_career) > 0

if __name__ == '__main__':
    test_ann_model_artifacts()
    test_top5_prediction_structure()
    print("Model tests passed.")

