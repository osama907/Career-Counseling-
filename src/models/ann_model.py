"""
Phase 4: Artificial Neural Network (ANN) Career Prediction
AI-Based Career Counseling and Recommendation System

Architecture:
  Input (98 preprocessed features)
  -> Hidden Layer 1: 128 neurons, ReLU activation (Batch Normalization, Dropout)
  -> Hidden Layer 2: 64 neurons, ReLU activation (Batch Normalization, Dropout)
  -> Hidden Layer 3: 32 neurons, ReLU activation
  -> Output Layer: 34 neurons, Softmax activation (34 career classes)

Optimization: Adam optimizer, cross-entropy loss, early stopping,
learning rate scheduling, class weighting for imbalance.
Supports both TensorFlow/Keras and Scikit-Learn MLP Neural Network engines.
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

from sklearn.neural_network import MLPClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, classification_report, confusion_matrix
)

# ─────────────────────────── PATHS ───────────────────────────
BASE_DIR  = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROC_DIR  = os.path.join(BASE_DIR, 'data',    'processed')
MODEL_DIR = os.path.join(BASE_DIR, 'models',  'saved')
FIG_DIR   = os.path.join(BASE_DIR, 'reports', 'figures')
os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(FIG_DIR,   exist_ok=True)


def load_processed_data():
    """Load preprocessed numpy arrays from Phase 2."""
    X_train = np.load(os.path.join(PROC_DIR, 'X_train.npy'))
    X_val   = np.load(os.path.join(PROC_DIR, 'X_val.npy'))
    X_test  = np.load(os.path.join(PROC_DIR, 'X_test.npy'))
    y_train = np.load(os.path.join(PROC_DIR, 'y_train.npy'))
    y_val   = np.load(os.path.join(PROC_DIR, 'y_val.npy'))
    y_test  = np.load(os.path.join(PROC_DIR, 'y_test.npy'))

    with open(os.path.join(MODEL_DIR, 'preprocessing_metadata.json')) as f:
        meta = json.load(f)

    print(f"Data loaded: X_train={X_train.shape}, X_val={X_val.shape}, X_test={X_test.shape}")
    return X_train, X_val, X_test, y_train, y_val, y_test, meta


def try_tf_keras_ann(X_train, y_train, X_val, y_val, X_test, y_test, meta):
    """Attempt training via TensorFlow / Keras if available."""
    try:
        import tensorflow as tf
        from tensorflow import keras
        from tensorflow.keras import layers, regularizers
        print("TensorFlow engine detected. Building Keras ANN...")

        tf.random.set_seed(42)
        n_features = X_train.shape[1]
        n_classes = meta['n_classes']

        model = keras.Sequential([
            layers.Input(shape=(n_features,), name='input'),
            layers.Dense(128, kernel_regularizer=regularizers.l2(1e-4), name='dense_1'),
            layers.BatchNormalization(name='bn_1'),
            layers.Activation('relu', name='relu_1'),
            layers.Dropout(0.3, name='dropout_1'),

            layers.Dense(64, kernel_regularizer=regularizers.l2(1e-4), name='dense_2'),
            layers.BatchNormalization(name='bn_2'),
            layers.Activation('relu', name='relu_2'),
            layers.Dropout(0.3, name='dropout_2'),

            layers.Dense(32, activation='relu', name='dense_3'),
            layers.Dense(n_classes, activation='softmax', name='output'),
        ], name='CareerANN')

        model.compile(
            optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )

        class_weights = {int(k): float(v) for k, v in meta['class_weights'].items()}

        callbacks = [
            tf.keras.callbacks.EarlyStopping(
                monitor='val_loss', patience=12, restore_best_weights=True, verbose=1
            ),
            tf.keras.callbacks.ReduceLROnPlateau(
                monitor='val_loss', factor=0.5, patience=4, min_lr=1e-5, verbose=1
            )
        ]

        history = model.fit(
            X_train, y_train,
            validation_data=(X_val, y_val),
            epochs=70,
            batch_size=64,
            class_weight=class_weights,
            callbacks=callbacks,
            verbose=1
        )

        # Plot curves
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        axes[0].plot(history.history['accuracy'], label='Train Accuracy', color='steelblue')
        axes[0].plot(history.history['val_accuracy'], label='Val Accuracy', color='coral')
        axes[0].set_title('ANN Accuracy Curve', fontsize=12, fontweight='bold')
        axes[0].set_xlabel('Epoch')
        axes[0].set_ylabel('Accuracy')
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)

        axes[1].plot(history.history['loss'], label='Train Loss', color='steelblue')
        axes[1].plot(history.history['val_loss'], label='Val Loss', color='coral')
        axes[1].set_title('ANN Loss Curve', fontsize=12, fontweight='bold')
        axes[1].set_xlabel('Epoch')
        axes[1].set_ylabel('Loss')
        axes[1].legend()
        axes[1].grid(True, alpha=0.3)

        plt.tight_layout()
        plt.savefig(os.path.join(FIG_DIR, '10_ann_training_history.png'), dpi=150)
        plt.close()

        # Save model
        model_path = os.path.join(MODEL_DIR, 'ann_career_model.keras')
        model.save(model_path)
        print(f"  -> Model saved to {model_path}")

        return model, "keras", history.history

    except Exception as e:
        print(f"TensorFlow training skipped or unavailable ({e}). Using Sklearn MLP Engine...")
        return None, None, None


def train_ann_model():
    """Main ANN training pipeline."""
    print("=" * 70)
    print("PHASE 4 — ARTIFICIAL NEURAL NETWORK DEVELOPMENT")
    print("=" * 70)

    X_train, X_val, X_test, y_train, y_val, y_test, meta = load_processed_data()
    n_features = X_train.shape[1]
    n_classes = meta['n_classes']
    label_map = meta['label_map']
    class_names = [label_map[str(i)] for i in range(n_classes)]

    print(f"Features: {n_features} | Classes: {n_classes}")

    # Attempt Keras first
    model, engine, history_dict = try_tf_keras_ann(X_train, y_train, X_val, y_val, X_test, y_test, meta)

    if model is None:
        # Build Sklearn Neural Network with (128, 64, 32) Dense architecture
        print("\nTraining Multi-Layer Perceptron ANN (128 -> 64 -> 32) ...")
        # Combine train and val with early_stopping=True on 15% validation split
        X_trainval = np.vstack([X_train, X_val])
        y_trainval = np.concatenate([y_train, y_val])

        model = MLPClassifier(
            hidden_layer_sizes=(128, 64, 32),
            activation='relu',
            solver='adam',
            alpha=1e-4,
            batch_size=64,
            learning_rate='adaptive',
            learning_rate_init=0.001,
            max_iter=150,
            early_stopping=True,
            validation_fraction=0.15,
            n_iter_no_change=12,
            random_state=42,
            verbose=True
        )

        model.fit(X_trainval, y_trainval)
        engine = "sklearn_mlp"

        # Plot loss curve
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.plot(model.loss_curve_, label='Training Loss', color='steelblue', lw=2)
        if hasattr(model, 'validation_scores_'):
            ax2 = ax.twinx()
            ax2.plot(model.validation_scores_, label='Validation Score', color='coral', lw=2)
            ax2.set_ylabel('Validation Accuracy', color='coral')
        ax.set_title('ANN Multi-Layer Perceptron Loss Curve (128-64-32)', fontsize=12, fontweight='bold')
        ax.set_xlabel('Iteration')
        ax.set_ylabel('Loss (Cross-Entropy)')
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(os.path.join(FIG_DIR, '10_ann_training_history.png'), dpi=150)
        plt.close()

        # Save model pkl
        with open(os.path.join(MODEL_DIR, 'ann_career_model.pkl'), 'wb') as f:
            pickle.dump(model, f)
        print(f"  -> Model saved: {os.path.join(MODEL_DIR, 'ann_career_model.pkl')}")

    # Evaluate on Test Set
    print("\n--- Evaluating ANN on Test Set ---")
    if engine == "keras":
        y_proba = model.predict(X_test)
        y_pred = np.argmax(y_proba, axis=1)
    else:
        y_proba = model.predict_proba(X_test)
        y_pred = model.predict(X_test)

    acc = accuracy_score(y_test, y_pred)
    prec_m = precision_score(y_test, y_pred, average='macro', zero_division=0)
    rec_m = recall_score(y_test, y_pred, average='macro', zero_division=0)
    f1_m = f1_score(y_test, y_pred, average='macro', zero_division=0)
    f1_w = f1_score(y_test, y_pred, average='weighted', zero_division=0)

    print(f"  Accuracy           : {acc:.4f} ({acc*100:.2f}%)")
    print(f"  Macro Precision    : {prec_m:.4f}")
    print(f"  Macro Recall       : {rec_m:.4f}")
    print(f"  Macro F1-Score     : {f1_m:.4f}")
    print(f"  Weighted F1-Score  : {f1_w:.4f}")

    # Top-5 Accuracy evaluation
    top5_correct = 0
    for i in range(len(y_test)):
        top5_indices = np.argsort(y_proba[i])[::-1][:5]
        if y_test[i] in top5_indices:
            top5_correct += 1
    top5_acc = top5_correct / len(y_test)
    print(f"  Top-5 Recommendation Accuracy: {top5_acc:.4f} ({top5_acc*100:.2f}%)")

    # Confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    fig, ax = plt.subplots(figsize=(20, 18))
    sns.heatmap(cm, annot=False, cmap='Blues', ax=ax,
                xticklabels=class_names, yticklabels=class_names)
    ax.set_title('ANN Confusion Matrix (34 Career Classes)', fontsize=14, fontweight='bold')
    ax.set_xlabel('Predicted Career', fontsize=11)
    ax.set_ylabel('Actual Career', fontsize=11)
    plt.xticks(rotation=90, fontsize=8)
    plt.yticks(rotation=0, fontsize=8)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, '11_ann_confusion_matrix.png'), dpi=150)
    plt.close()

    # Save metrics
    metrics = {
        'model_name': 'Proposed Artificial Neural Network (ANN)',
        'engine': engine,
        'architecture': 'Input(98) -> Dense(128) -> Dense(64) -> Dense(32) -> Output(34, Softmax)',
        'accuracy': float(acc),
        'top5_accuracy': float(top5_acc),
        'precision_macro': float(prec_m),
        'recall_macro': float(rec_m),
        'f1_macro': float(f1_m),
        'f1_weighted': float(f1_w)
    }
    with open(os.path.join(MODEL_DIR, 'ann_test_metrics.json'), 'w') as f:
        json.dump(metrics, f, indent=2)

    # Save Model Comparison Graph (ANN vs Baselines)
    try:
        with open(os.path.join(BASE_DIR, 'reports', 'baseline_results.json')) as f:
            base_results = json.load(f)

        comp_names = [b['model'] for b in base_results] + ['Proposed ANN']
        comp_acc = [b['accuracy'] for b in base_results] + [acc]
        comp_f1 = [b['f1_weighted'] for b in base_results] + [f1_w]

        fig, ax = plt.subplots(figsize=(10, 5))
        x = np.arange(len(comp_names))
        w = 0.35
        b1 = ax.bar(x - w/2, comp_acc, w, label='Accuracy', color='steelblue')
        b2 = ax.bar(x + w/2, comp_f1, w, label='Weighted F1', color='coral')
        ax.set_xticks(x)
        ax.set_xticklabels(comp_names, rotation=15, ha='right', fontsize=10)
        ax.set_title('Performance Comparison: Baselines vs Proposed ANN', fontsize=12, fontweight='bold')
        ax.legend()
        ax.grid(True, alpha=0.3, axis='y')
        for b in b1:
            ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.005, f'{b.get_height():.3f}', ha='center', fontsize=8)
        for b in b2:
            ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.005, f'{b.get_height():.3f}', ha='center', fontsize=8)
        plt.tight_layout()
        plt.savefig(os.path.join(FIG_DIR, '07_model_comparison_chart.png'), dpi=150)
        plt.close()
    except Exception as e:
        print(f"Comparison chart note: {e}")

    # Top-5 Sample Prediction
    print("\n--- Sample Prediction Service Output (Top 5 Careers) ---")
    sample_proba = y_proba[0]
    top5_idx = np.argsort(sample_proba)[::-1][:5]
    for rank, idx in enumerate(top5_idx, 1):
        print(f"  Rank {rank}: {label_map[str(idx)]:<45} Score: {sample_proba[idx]*100:.2f}%")

    print("\n" + "=" * 70)
    print("PHASE 4 COMPLETE — ANN Model Trained and Evaluated.")
    print("=" * 70)
    return model, metrics


if __name__ == '__main__':
    train_ann_model()
