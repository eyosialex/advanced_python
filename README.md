# Learn Python to ML Model Development

A sequential learning repository from Python basics to Machine Learning model development.

## What Each Part Does

### 1. `01_python_basics/` — Python Fundamentals
Covers core Python building blocks: lists (`01_lists.py`), tuples (`02_tuples.py`), dictionaries (`03_dictionaries.py`, `04_dictionary_exercise.py`), functions with `*args`/`**kwargs` (`05_functions.py`), and variable scope (`06_variable_scope.py`).

### 2. `02_object_oriented_programming/` — OOP Concepts
Demonstrates classes and objects (`01_classes_and_objects.py`), encapsulation and private variables (`02_encapsulation_private_vars.py`), inheritance (`03_inheritance.py`), composition (`04_composition.py`), and abstraction with `ABC` (`05_abstraction.py`).

### 3. `03_oop_library_project/` — Library Management CLI Project
Applies OOP in a modular CLI app separating data `models/` (`Book`, `Ebook`, `Library`, `Member`, `Student`, `BankAccount`), business logic in `services/library_service.py`, and input helpers in `utils/helpers.py`.

### 4. `04_data_and_math_foundations/` — NumPy Metrics & Data Cleaning
- `01_numpy_metrics_and_r2.py`: Computes SSE, MSE, RMSE, SST, and $R^2$ from scratch with NumPy.
- `02_data_cleaning_and_eda.py`: Handles deduplication, median imputation, one-hot encoding, standardization, and EDA plots.

### 5. `05_supervised_learning/` — Regression & Classification
- `01_regression_from_scratch/`: Builds linear regression (Normal Equation, train/test split), gradient descent (1D intuition, loss tracking, Batch, SGD, Mini-Batch), and regularization (Ridge, Lasso, Elastic Net) with NumPy.
- `02_regression_scikit_learn/`: Compares OLS, Ridge, Lasso, `lasso_path`, and Orthogonal Matching Pursuit (`OMP`) using Scikit-Learn.
- `03_classification/`: Covers Logistic Regression, KNN (from scratch and Scikit-Learn with CV), Decision Trees, and Random Forests.

### 6. `06_unsupervised_learning/` — Clustering & Dimensionality Reduction
- `01_clustering/`: Implements K-Means, Elbow & Silhouette selection, Agglomerative & Divisive hierarchical clustering, and DBSCAN (from scratch and Scikit-Learn).
- `02_dimensionality_reduction/`: Implements sample covariance, eigendecomposition, and PCA from scratch using NumPy.

### 7. `07_model_development_and_evaluation/` — Pipelines & Tuning
`01_pipelines_kfold_gridsearch.py` combines `StandardScaler` + `Ridge` inside a leak-free `Pipeline`, tunes hyperparameters with `KFold` + `GridSearchCV`, evaluates on a test set, and plots learning curves.

## How to Run

Install ML dependencies (optional for Steps 1–3):

```bash
pip install -r requirements.txt
```

Run the Library CLI app or any individual lesson script:

```bash
python main.py
python 01_python_basics/01_lists.py
```
