"""
Phase 1: Dataset Inspection and Exploratory Data Analysis
AI-Based Career Counseling and Recommendation System
FYP - Computer Science Department

This script reads the original dataset, performs comprehensive EDA,
and generates a structured analysis report. The original dataset is
NEVER modified.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')   # Non-interactive backend (no display needed)
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import os
import json
import warnings
warnings.filterwarnings('ignore')

import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# ─────────────────────────── PATHS ───────────────────────────
BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_PATH   = os.path.join(BASE_DIR, 'data', 'raw', 'career_pred.csv')
FIG_DIR    = os.path.join(BASE_DIR, 'reports', 'figures')
REPORT_DIR = os.path.join(BASE_DIR, 'reports')
os.makedirs(FIG_DIR,    exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

TARGET_COL    = 'Suggested Job Role'
EXCLUDE_COLS  = ['In a Realtionship?']   # sic – original spelling preserved

# ─────────────────────── HELPER UTILITIES ────────────────────
def save_fig(name: str, dpi: int = 150):
    path = os.path.join(FIG_DIR, name)
    plt.savefig(path, dpi=dpi, bbox_inches='tight')
    plt.close()
    print(f"  → Saved: {path}")

# ═══════════════════════════════════════════════════════════════
# STEP 1 – Load Dataset
# ═══════════════════════════════════════════════════════════════
print("=" * 70)
print("PHASE 1 — EXPLORATORY DATA ANALYSIS")
print("=" * 70)
print(f"\n[1] Loading dataset from:\n    {RAW_PATH}\n")

df = pd.read_csv(RAW_PATH)

print(f"  Rows    : {df.shape[0]:,}")
print(f"  Columns : {df.shape[1]}")

# ═══════════════════════════════════════════════════════════════
# STEP 2 – Column Overview
# ═══════════════════════════════════════════════════════════════
print("\n[2] COLUMN NAMES AND DATA TYPES")
print("-" * 70)
col_info = []
for i, col in enumerate(df.columns):
    dtype   = str(df[col].dtype)
    n_unique = df[col].nunique()
    n_null  = df[col].isnull().sum()
    sample  = df[col].dropna().iloc[0] if len(df[col].dropna()) > 0 else 'N/A'
    col_info.append({
        'index':    i + 1,
        'column':   col,
        'dtype':    dtype,
        'unique':   n_unique,
        'nulls':    n_null,
        'sample':   str(sample)
    })
    print(f"  {i+1:2d}. {col:<45} dtype={dtype:<10} unique={n_unique:<6} nulls={n_null}")

# ═══════════════════════════════════════════════════════════════
# STEP 3 – Target Column Analysis
# ═══════════════════════════════════════════════════════════════
print(f"\n[3] TARGET COLUMN: '{TARGET_COL}'")
print("-" * 70)
target_counts = df[TARGET_COL].value_counts()
target_pct    = df[TARGET_COL].value_counts(normalize=True) * 100
print(f"  Number of unique career classes : {df[TARGET_COL].nunique()}")
print(f"\n  Career class distribution:")
for career, count in target_counts.items():
    bar = '#' * int(target_pct[career])
    print(f"  {career:<40} {count:>5}  ({target_pct[career]:.2f}%) {bar}")

# Save target list to JSON
target_classes = sorted(df[TARGET_COL].unique().tolist())
with open(os.path.join(REPORT_DIR, 'target_classes.json'), 'w') as f:
    json.dump({'classes': target_classes, 'count': len(target_classes)}, f, indent=2)
print(f"\n  → Saved target class list to reports/target_classes.json")

# ═══════════════════════════════════════════════════════════════
# STEP 4 – Numerical vs Categorical Feature Identification
# ═══════════════════════════════════════════════════════════════
print("\n[4] FEATURE TYPE IDENTIFICATION")
print("-" * 70)

non_feature_cols = [TARGET_COL] + EXCLUDE_COLS
feature_cols     = [c for c in df.columns if c not in non_feature_cols]

num_cols  = df[feature_cols].select_dtypes(include=[np.number]).columns.tolist()
cat_cols  = df[feature_cols].select_dtypes(exclude=[np.number]).columns.tolist()

print(f"  Total feature columns : {len(feature_cols)}")
print(f"  Numerical features    : {len(num_cols)}")
print(f"  Categorical features  : {len(cat_cols)}")
print(f"\n  Numerical : {num_cols}")
print(f"\n  Categorical : {cat_cols}")

# Save feature metadata
feature_meta = {
    'numerical':    num_cols,
    'categorical':  cat_cols,
    'target':       TARGET_COL,
    'excluded':     EXCLUDE_COLS,
    'total_features': len(feature_cols)
}
with open(os.path.join(REPORT_DIR, 'feature_metadata.json'), 'w') as f:
    json.dump(feature_meta, f, indent=2)

# ═══════════════════════════════════════════════════════════════
# STEP 5 – Statistical Summary (Numerical)
# ═══════════════════════════════════════════════════════════════
print("\n[5] STATISTICAL SUMMARY — NUMERICAL FEATURES")
print("-" * 70)
num_stats = df[num_cols].describe(percentiles=[0.01, 0.25, 0.5, 0.75, 0.99]).T
num_stats['skewness'] = df[num_cols].skew()
num_stats['kurtosis'] = df[num_cols].kurtosis()
print(num_stats.to_string())
num_stats.to_csv(os.path.join(REPORT_DIR, 'numerical_stats.csv'))

# ═══════════════════════════════════════════════════════════════
# STEP 6 – Categorical Feature Summary
# ═══════════════════════════════════════════════════════════════
print("\n[6] CATEGORICAL FEATURE SUMMARY")
print("-" * 70)
cat_summary = []
for col in cat_cols:
    vc = df[col].value_counts()
    cat_summary.append({
        'feature':     col,
        'unique_vals': df[col].nunique(),
        'top_value':   vc.index[0] if len(vc) > 0 else 'N/A',
        'top_freq':    int(vc.iloc[0]) if len(vc) > 0 else 0,
        'values':      df[col].unique().tolist()
    })
    print(f"\n  {col} ({df[col].nunique()} unique):")
    for val, cnt in vc.items():
        print(f"    {str(val):<50} {cnt}")
cat_df = pd.DataFrame(cat_summary)
cat_df.to_csv(os.path.join(REPORT_DIR, 'categorical_summary.csv'), index=False)

# ═══════════════════════════════════════════════════════════════
# STEP 7 – Missing Values & Duplicates
# ═══════════════════════════════════════════════════════════════
print("\n[7] MISSING VALUES AND DUPLICATES")
print("-" * 70)
null_counts   = df.isnull().sum()
null_pct      = df.isnull().mean() * 100
dup_rows      = df.duplicated().sum()

print(f"  Duplicate rows   : {dup_rows}")
print(f"  Columns with nulls:")
cols_with_nulls = null_counts[null_counts > 0]
if len(cols_with_nulls) == 0:
    print("    → No missing values detected.")
else:
    for col, cnt in cols_with_nulls.items():
        print(f"    {col:<45} {cnt} ({null_pct[col]:.2f}%)")

# ═══════════════════════════════════════════════════════════════
# STEP 8 – Leakage Investigation
# ═══════════════════════════════════════════════════════════════
print("\n[8] DATA LEAKAGE INVESTIGATION")
print("-" * 70)
leakage_flags = []
leakage_keywords = ['career', 'job', 'role', 'salary', 'employ', 'work', 'occupation']
for col in feature_cols:
    lower = col.lower()
    for kw in leakage_keywords:
        if kw in lower:
            leakage_flags.append({'column': col, 'keyword': kw})
            print(f"  ⚠  Potential leakage/redundancy: '{col}' (keyword: '{kw}')")

if 'interested career area' in [c.lower() for c in feature_cols]:
    actual = [c for c in feature_cols if 'interested career area' in c.lower()]
    print(f"\n  !! HIGH-RISK leakage: {actual}")
    print("     → 'interested career area' may directly encode the target.")

salary_cols = [c for c in feature_cols if 'salary' in c.lower() or 'salary' in c.lower()]
if len(salary_cols) > 1:
    print(f"\n  !! Potential duplicate salary columns: {salary_cols}")

# ═══════════════════════════════════════════════════════════════
# STEP 9 – Outlier Detection
# ═══════════════════════════════════════════════════════════════
print("\n[9] OUTLIER DETECTION (Z-score |z| > 3)")
print("-" * 70)
outlier_report = {}
for col in num_cols:
    z_scores  = np.abs(stats.zscore(df[col].dropna()))
    n_outliers = int((z_scores > 3).sum())
    outlier_report[col] = n_outliers
    if n_outliers > 0:
        print(f"  {col:<45} outliers: {n_outliers}")
if all(v == 0 for v in outlier_report.values()):
    print("  → No significant outliers detected (z > 3).")

# ═══════════════════════════════════════════════════════════════
# STEP 10 – VISUALIZATIONS
# ═══════════════════════════════════════════════════════════════
print("\n[10] GENERATING VISUALIZATIONS …")
print("-" * 70)

# 10a. Target class distribution (bar chart)
print("  Generating: target class distribution …")
fig, ax = plt.subplots(figsize=(16, 7))
colors = sns.color_palette("husl", len(target_counts))
bars = ax.bar(range(len(target_counts)), target_counts.values, color=colors)
ax.set_xticks(range(len(target_counts)))
ax.set_xticklabels(target_counts.index, rotation=90, fontsize=8)
ax.set_title('Career Category Distribution (Target Classes)', fontsize=14, fontweight='bold')
ax.set_xlabel('Career Category')
ax.set_ylabel('Count')
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10,
            str(int(bar.get_height())), ha='center', va='bottom', fontsize=7)
plt.tight_layout()
save_fig('01_target_distribution.png')

# 10b. Numerical feature distributions
if len(num_cols) > 0:
    print("  Generating: numerical feature distributions …")
    n_num = len(num_cols)
    ncols = 4
    nrows = (n_num + ncols - 1) // ncols
    fig, axes = plt.subplots(nrows, ncols, figsize=(16, nrows * 3))
    axes = axes.flatten()
    for i, col in enumerate(num_cols):
        axes[i].hist(df[col].dropna(), bins=30, color='steelblue', alpha=0.7, edgecolor='white')
        axes[i].set_title(col, fontsize=8, fontweight='bold')
        axes[i].set_xlabel('Value', fontsize=7)
        axes[i].set_ylabel('Count', fontsize=7)
    for j in range(i + 1, len(axes)):
        axes[j].set_visible(False)
    plt.suptitle('Numerical Feature Distributions', fontsize=13, fontweight='bold', y=1.01)
    plt.tight_layout()
    save_fig('02_numerical_distributions.png')

# 10c. Correlation heatmap (numerical features)
if len(num_cols) > 1:
    print("  Generating: correlation heatmap …")
    corr = df[num_cols].corr()
    fig, ax = plt.subplots(figsize=(max(10, len(num_cols)), max(8, len(num_cols) - 2)))
    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='coolwarm',
                center=0, square=True, linewidths=0.5, ax=ax,
                annot_kws={'size': 7})
    ax.set_title('Correlation Matrix — Numerical Features', fontsize=13, fontweight='bold')
    plt.tight_layout()
    save_fig('03_correlation_heatmap.png')

# 10d. Categorical feature value counts
if len(cat_cols) > 0:
    print("  Generating: categorical feature value counts …")
    # Limit to first 12 for readability
    plot_cats = cat_cols[:12]
    ncols = 3
    nrows = (len(plot_cats) + ncols - 1) // ncols
    fig, axes = plt.subplots(nrows, ncols, figsize=(18, nrows * 4))
    axes = axes.flatten()
    for i, col in enumerate(plot_cats):
        vc = df[col].value_counts().head(10)
        axes[i].barh(vc.index.astype(str), vc.values, color='coral', alpha=0.8)
        axes[i].set_title(col, fontsize=9, fontweight='bold')
        axes[i].set_xlabel('Count', fontsize=8)
    for j in range(i + 1, len(axes)):
        axes[j].set_visible(False)
    plt.suptitle('Categorical Feature Value Frequencies (top 10 each)',
                 fontsize=13, fontweight='bold')
    plt.tight_layout()
    save_fig('04_categorical_distributions.png')

# 10e. Box-plots of numerical features grouped by a sample target
if len(num_cols) > 0:
    print("  Generating: box-plots (numerical vs target) …")
    sample_col = num_cols[0]
    top_classes = target_counts.head(10).index.tolist()
    subset = df[df[TARGET_COL].isin(top_classes)][[sample_col, TARGET_COL]]
    fig, ax = plt.subplots(figsize=(16, 6))
    subset.boxplot(column=sample_col, by=TARGET_COL, ax=ax, rot=90, fontsize=8)
    ax.set_title(f'{sample_col} by Career Category (top 10)', fontsize=12)
    ax.set_xlabel('Career Category', fontsize=10)
    ax.set_ylabel(sample_col, fontsize=10)
    plt.suptitle('')
    plt.tight_layout()
    save_fig('05_boxplots_numerical_vs_target.png')

# ═══════════════════════════════════════════════════════════════
# STEP 11 – Save Summary Stats JSON
# ═══════════════════════════════════════════════════════════════
eda_summary = {
    'dataset_path':      RAW_PATH,
    'shape':             {'rows': int(df.shape[0]), 'cols': int(df.shape[1])},
    'duplicate_rows':    int(dup_rows),
    'missing_values':    int(null_counts.sum()),
    'target_col':        TARGET_COL,
    'n_target_classes':  int(df[TARGET_COL].nunique()),
    'target_classes':    target_classes,
    'n_numerical_features':   len(num_cols),
    'n_categorical_features': len(cat_cols),
    'numerical_features':     num_cols,
    'categorical_features':   cat_cols,
    'excluded_cols':          EXCLUDE_COLS,
    'leakage_flags':          leakage_flags,
    'outlier_report':         outlier_report,
}
with open(os.path.join(REPORT_DIR, 'eda_summary.json'), 'w') as f:
    json.dump(eda_summary, f, indent=2)

print("\n" + "=" * 70)
print("PHASE 1 COMPLETE")
print("=" * 70)
print(f"  Figures  → reports/figures/")
print(f"  Reports  → reports/")
print("=" * 70)

