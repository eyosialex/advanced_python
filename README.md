# Learn Python to Machine Learning Model Development

A sequential, hands-on repository designed to take you step-by-step from **Python fundamentals from scratch** to **Object-Oriented Programming**, **Data Preprocessing**, **Supervised & Unsupervised Machine Learning**, and **ML Model Evaluation & Pipelines**.

---

## Detailed Guide by Stage

### Step 1: `01_python_basics/` — Core Python from Scratch
Introduces Python's built-in data structures, functions, and variable scoping rules:
- **`01_lists.py`**: Creating lists, positive/negative indexing, concatenation (`+`), in-place mutability, `.append()`, slice replacement/deletion, clearing (`[:] = []`), and `len()`.
- **`02_tuples.py`**: Creating immutable sequences with `( )`, accessing elements by index, why reassignment raises `TypeError`, and unpacking tuple values into variables.
- **`03_dictionaries.py`**: Storing nested student records (`dict` of `dict`s), iterating with `.items()`, and filtering records conditionally with `continue`.
- **`04_dictionary_exercise.py`**: Mapping names to score lists, computing per-student averages (`sum(scores) / len(scores)`), assigning grades via `if/elif/else`, and accessing the last score (`scores[-1]`).
- **`05_functions.py`**: Defining functions with default values, positional vs. keyword arguments, variadic arguments (`*args` as a tuple, `**kwargs` as a dictionary), and function type annotations (`__annotations__`).
- **`06_variable_scope.py`**: Demonstrates Python's LEGB scope resolution (`local`, enclosing via `nonlocal`, and module-level via `global`).

---

### Step 2: `02_object_oriented_programming/` — Object-Oriented Programming (OOP)
Builds the core OOP pillars used in real Python software:
- **`01_classes_and_objects.py`**: Defining classes with `__init__`, distinguishing shared class attributes (`kind`) from per-instance attributes (`name`, `age`, `tricks`), and calling instance methods.
- **`02_encapsulation_private_vars.py`**: Explains `_name` (internal-use convention) vs. `__age` (name mangling to `_Person__age`) and accessing private state cleanly through a getter method (`get_age()`).
- **`03_inheritance.py`**: Creating a parent class (`Animal`) and subclass (`Dog`), reusing parent initialization via `super().__init__()`, and overriding `display()`.
- **`04_composition.py`**: Demonstrates "has-a" relationships by passing an `Engine` object into a `Car` object instead of using inheritance.
- **`05_abstraction.py`**: Using `abc.ABC` and `@abstractmethod` (`AnimalAbstract`) to enforce a common interface (`sound()`) implemented polymorphically by `DogAbstract` and `CatAbstract`.

---

### Step 3: `03_oop_library_project/` — Modular Python OOP Application
Applies Step 1 and Step 2 in an interactive **Library Management System** organized into clean layers:
- **`models/` (Domain Objects)**:
  - `book.py`: `Book` class tracking availability and `totalbook` via instance methods (`borrow()`, `return_book()`), `@classmethod` (`get_total_books()`), and `@staticmethod` (`check_page()`).
  - `ebook.py`: `Ebook(Book)` subclass extending `Book` with `file_size` and overriding `display()`.
  - `library.py`: `Library` catalog storing `Book` objects by ISBN and `Member` objects by ID, plus title search.
  - `member.py`: `Member` class tracking borrowed books per user.
  - `student.py` & `bank_account.py`: Additional OOP practice models (`Student.is_honors()`, `BankAccount` with private `__balance` validation).
- **`services/library_service.py` (Business Logic)**: Coordinates member registration (`M001`, `M002`, ...), adding books, borrowing/returning validation, and listing inventory.
- **`utils/helpers.py` (Utilities)**: Reusable CLI helpers (`print_section()`, `prompt_positive_int()` for safe numeric input).
- **`main.py` (and root `main.py`)**: Interactive menu CLI (Options `1`–`6` manage the library; Option `7` runs OOP lesson & model demos; Option `8` exits).

---

### Step 4: `04_data_and_math_foundations/` — NumPy Metrics, Data Cleaning & EDA
Prepares raw data and mathematical evaluation metrics before building ML models:
- **`01_numpy_metrics_and_r2.py`**: Computes regression error metrics from scratch using NumPy: residuals ($e = y - \hat{y}$), Sum of Squared Errors ($\text{SSE}$), $\text{MSE}$, $\text{RMSE}$, Total Sum of Squares ($\text{SST}$), and Coefficient of Determination ($R^2 = 1 - \frac{\text{SSE}}{\text{SST}}$).
- **`02_data_cleaning_and_eda.py`**: Walks through a full tabular preprocessing pipeline on student records—inspecting missing values, removing duplicate rows, imputing missing numerical values with column medians, one-hot encoding categorical columns (`pd.get_dummies`), standardizing features (`StandardScaler`), and plotting histograms and boxplots.

---

### Step 5: `05_supervised_learning/` — Regression & Classification
Covers supervised ML algorithms both **from scratch in NumPy** and **with Scikit-Learn**:

#### `01_regression_from_scratch/`
- **`01_feature_matrix_setup.py`**: Builds a multi-feature matrix $X$, prepends a bias column of 1s, solves least squares via the Moore–Penrose pseudoinverse ($\beta = \text{pinv}(X^T X) X^T y$), and evaluates $\text{SSE}$, $\text{MSE}$, $\text{RMSE}$, and $R^2$.
- **`02_linear_regression_normal_equation.py`**: Solves 1D linear regression analytically using the Normal Equation $\beta = (X^T X)^{-1} X^T y$.
- **`03_train_test_split_linear_regression.py`**: Generates synthetic housing data, performs an 80/20 split, standardizes features using **training statistics only** (preventing data leakage), optimizes $\beta$ with Gradient Descent, recovers original-scale coefficients, and compares Train vs. Test MSE.
- **`04_gradient_descent_intuition.py`**: Minimizes $L(w) = (w - 3)^2$ to show how learning rate $\alpha$ controls behavior: slow convergence ($\alpha=0.05$), fast convergence ($\alpha=0.4$), and divergence ($\alpha=2.1$).
- **`05_gradient_descent_loss_tracking.py`**: Records MSE at every epoch of gradient descent and plots the convergence curve.
- **`06_batch_gradient_descent.py`**: Computes the exact MSE gradient $\frac{2}{n} X^T(X\beta - y)$ across all training samples per update.
- **`07_stochastic_gradient_descent.py`**: Shuffles samples each epoch and updates $\beta$ one observation at a time ($2 x_i (x_i \cdot \beta - y_i)$).
- **`08_mini_batch_gradient_descent.py`**: Updates $\beta$ using shuffled mini-batches (`batch_size=2`), balancing Batch GD stability and SGD speed.
- **`09_ridge_regression_l2.py`**: Adds an L2 penalty $\lambda \|\beta_{1:}\|_2^2$ (masking out the intercept with matrix $D$) and prints MSE, L2 penalty, and total loss.
- **`10_lasso_regression_l1.py`**: Implements L1 Lasso via Coordinate Descent and soft-thresholding, demonstrating how irrelevant noise features shrink to exact zero.
- **`11_elastic_net_regression.py`**: Combines L1 and L2 penalties using Proximal Gradient Descent (smooth MSE + L2 step followed by L1 soft-thresholding).

#### `02_regression_scikit_learn/`
- **`01_synthetic_regression_data.py`**: Uses `make_regression` to generate datasets with known informative vs. zero-weight features.
- **`02_ols_vs_ridge_regression.py`**: Visualizes high variance in Ordinary Least Squares vs. stability in `Ridge` across noisy perturbations.
- **`03_lasso_regression.py`**: Fits `sklearn.linear_model.Lasso` and inspects learned coefficients and predictions.
- **`04_lasso_regularization_path.py`**: Computes coefficient trajectories across `alphas = [5.0, 1.0, 0.5]` using `lasso_path`.
- **`05_orthogonal_matching_pursuit.py`**: Recovers a sparse signal from noisy/clean measurements using `OrthogonalMatchingPursuit` and `OrthogonalMatchingPursuitCV`.

#### `03_classification/`
- **`01_logistic_regression.py`**: Classifies handwritten digits (`load_digits`, binary split `digit > 4`) and compares L1, Elastic-Net, and L2 weight sparsity and accuracy across regularization strengths `C`.
- **`02_knn_from_scratch.py`**: Implements K-Nearest Neighbors using Euclidean distance and majority voting (`Counter`).
- **`03_knn_scikit_learn.py`**: Uses stratified train/test split, leak-free `StandardScaler`, and a `Pipeline` inside 5-fold cross-validation to find the optimal `k`.
- **`04_decision_tree_classifier.py`**: Inspects entropy, split thresholds, and probabilities on a loan-approval stump, then evaluates a depth-3 Gini tree with `classification_report` and `export_text` rules on the Iris dataset.
- **`05_random_forest_classifier.py`**: Trains a 5-tree `RandomForestClassifier` with bootstrap sampling and feature subsampling, plotting each tree and comparing individual votes to the ensemble prediction.

---

### Step 6: `06_unsupervised_learning/` — Clustering & Dimensionality Reduction

#### `01_clustering/`
- **`01_kmeans_basics.py`**: Partitions 2D points into `K=2` clusters using `KMeans(init="k-means++")` and inspects labels, centroids, and WCSS (`inertia_`).
- **`02_kmeans_elbow_and_silhouette.py`**: Sweeps `K` across clusters to plot both the **Elbow Method** (WCSS) and **Silhouette Score** to identify the optimal number of clusters.
- **`03_agglomerative_clustering.py`**: Performs bottom-up hierarchical clustering with average linkage and plots the merge **dendrogram**.
- **`04_divisive_clustering.py`**: Demonstrates top-down clustering by iteratively splitting the highest-variance cluster with 2-Means.
- **`05_dbscan_from_scratch.py`**: Implements density-based clustering (`region_query`, `expand_cluster`), distinguishing core points, border points, and `-1` noise outliers.
- **`06_dbscan_scikit_learn.py`**: Applies `sklearn.cluster.DBSCAN` to the same dataset for direct comparison with the scratch version.

#### `02_dimensionality_reduction/`
- **`01_covariance_matrix_and_eigen.py`**: Implements sample mean, centering, covariance matrix $C = \frac{1}{n-1} X_c^T X_c$, eigendecomposition, explained variance, and projection in NumPy—verified against `np.cov` and symmetry/reconstruction checks.
- **`02_pca_from_scratch.py`**: Walks through the full 3D-to-2D PCA pipeline step-by-step and reports variance retained.

---

### Step 7: `07_model_development_and_evaluation/` — Pipelines, CV & Tuning
- **`01_pipelines_kfold_gridsearch.py`**: Brings together production ML best practices:
  1. Holds out a 20% unseen test set (`train_test_split`).
  2. Wraps `StandardScaler()` and `Ridge()` inside `make_pipeline` so scaling happens inside every fold with zero data leakage.
  3. Tunes `ridge__alpha` with 5-fold `KFold` and `GridSearchCV`.
  4. Evaluates the best pipeline on the held-out test set.
  5. Plots a `learning_curve` (Training MSE vs. Validation MSE across training sizes) to diagnose underfitting vs. overfitting.

---

## How to Run

Steps **1–3** require only standard Python. Steps **4–7** require the data science packages listed in [requirements.txt](requirements.txt):

```bash
pip install -r requirements.txt
```

Run the interactive OOP Library CLI from the repository root (or inside `03_oop_library_project/`):

```bash
python main.py
# or
python 03_oop_library_project/main.py
```

Run any individual lesson script in order:

```bash
python 01_python_basics/01_lists.py
python 05_supervised_learning/01_regression_from_scratch/03_train_test_split_linear_regression.py
python 07_model_development_and_evaluation/01_pipelines_kfold_gridsearch.py
```
