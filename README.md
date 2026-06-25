# 🚀 Machine Learning & AI Engineering Challenges

Welcome to my central repository for daily machine learning challenges and structural engineering implementations. This repository serves as a professional portfolio tracking my hands-on transition from classical modeling to production-grade **MLOps (Machine Learning Operations)** architectures.

The core goal of this repository is to demonstrate clean code formatting, dataset reproducibility, pipeline automation, and modular software engineering principles applied directly to AI/ML systems.

---

## 🛠️ Tech Stack & Toolkit

* **Core Languages:** Python (Core Engine), Bash
* **Data & Modeling:** Pandas, NumPy, Scikit-Learn, SciPy
* **Architectures:** Linear Models, Tree-based Classifiers, Ensemble Methods, Neural Networks
* **Configuration & Serialization:** PyYAML, Pickle / Joblib

---

## 📅 Roadmap & Daily Challenge Progress

Below is the automated logging tracker for individual challenges. Each project folder contains its own self-contained logic modules.

| Day / Tracker | Challenge Name | Concepts Covered | Architecture / Tools Used | Status |
| :---: | :--- | :--- | :--- | :---: |
| **01** | Titanic Survival Prediction | Exploratory Data Analysis (EDA), Missing Value Imputation, Categorical Encoding | Random Forest, Scikit-Learn ColumnTransformer | ✅ Completed |
| **02** | Housing Price Regression | Feature Interaction, Outlier Detection, Advanced Scaling | Gradient Boosting, Ridge Regression | ⏳ In Progress |
| **03** | Customer Segmentation | Unsupervised Learning, Dimensionality Reduction | K-Means Clustering, PCA | 📅 Upcoming |
| **04** | Text Sentiment Classifier | Tokenization, TF-IDF, Sparse Matrix Representations | Naive Bayes, NLTK | 📅 Upcoming |

---

## 🏗️ Production Project Blueprint

When implementing standalone modular projects, the repository adheres to a strict, production-ready enterprise workflow instead of single-file script dumps:

```text
challenge-folder/
│
├── config/
│   └── config.yaml          # All parameters, file paths, and hyperparameters
│
├── data/
│   └── raw/                 # Local data storage (strictly added to .gitignore)
│
├── src/                     # Isolated pipeline logic execution modules
│   ├── __init__.py
│   ├── ingestion.py         # Module 1: Safe extraction and validation of raw files
│   ├── preprocessing.py     # Module 2: Unified Scikit-Learn Preprocessing Transformers
│   ├── train.py             # Module 3: Model construction and hyperparameter injection
│   └── evaluate.py          # Module 4: Rigorous statistical accuracy evaluation gates
│
├── models/                  # Saved serialized binary model artifacts (.pkl)
├── pipeline_runner.py       # Single entry orchestration file to run the pipeline
└── requirements.txt         # Explicit environment library dependency lockfile