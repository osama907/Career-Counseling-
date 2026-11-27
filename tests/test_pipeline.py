"""
Unit Test: Data Preprocessing Pipeline
"""

import os
import sys
import numpy as np
import pytest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

def test_processed_data_files():
    proc_dir = os.path.join(BASE_DIR, 'data', 'processed')
    assert os.path.exists(os.path.join(proc_dir, 'X_train.npy')), "X_train.npy missing"
    assert os.path.exists(os.path.join(proc_dir, 'y_train.npy')), "y_train.npy missing"
    assert os.path.exists(os.path.join(proc_dir, 'X_test.npy')), "X_test.npy missing"
    assert os.path.exists(os.path.join(proc_dir, 'y_test.npy')), "y_test.npy missing"

    X_train = np.load(os.path.join(proc_dir, 'X_train.npy'))
    y_train = np.load(os.path.join(proc_dir, 'y_train.npy'))

    assert X_train.shape[0] == 14000, f"Expected 14000 training samples, got {X_train.shape[0]}"
    assert X_train.shape[1] == 98, f"Expected 98 transformed features, got {X_train.shape[1]}"
    assert len(y_train) == 14000
    assert not np.isnan(X_train).any(), "NaN values detected in preprocessed features"

if __name__ == '__main__':
    test_processed_data_files()
    print("Pipeline tests passed.")

