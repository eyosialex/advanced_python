"""Step 5.3.3: K-Nearest Neighbors (KNN) with Scikit-Learn & Cross-Validation.

Workflow demonstrated (without data leakage):
1. Generate synthetic non-linear two-moons classification data
2. Split into stratified train/test sets (70% / 30%)
3. Standardize features using ONLY training statistics (distance-based models
   like KNN require feature scaling so large-scale features don't dominate)
4. Train and evaluate KNN (k=5) on the held-out test set
5. Tune `k` from 1 to 20 using a `Pipeline(StandardScaler, KNeighborsClassifier)`
   inside 5-fold cross-validation so each fold scales independently
"""

import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import make_moons
from sklearn.metrics import accuracy_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# 1. Generate synthetic non-linear classification dataset
X, y = make_moons(n_samples=300, noise=0.3, random_state=42)

# 2. Stratified train/test split (preserves class balance)
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y,
)

# 3. Fit scaler ONLY on training data, then apply to test data
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 4. Train and evaluate baseline KNN (k=5)
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train_scaled, y_train)
y_pred = knn.predict(X_test_scaled)
print(f"Baseline Test Accuracy (k=5): {accuracy_score(y_test, y_pred):.2f}")

# 5. Tune k with 5-fold Cross-Validation using a leak-free Pipeline
k_range = range(1, 21)
cv_scores = []

for k in k_range:
    pipeline = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k))
    scores = cross_val_score(pipeline, X_train, y_train, cv=5, scoring="accuracy")
    cv_scores.append(scores.mean())

best_k = k_range[int(np.argmax(cv_scores))]
print(f"Best k from 5-fold CV: {best_k} (CV Accuracy: {max(cv_scores):.3f})")

# Evaluate best_k on the unseen test set
best_model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=best_k))
best_model.fit(X_train, y_train)
print(f"Tuned Test Accuracy (k={best_k}): {best_model.score(X_test, y_test):.2f}")

# 6. Plot CV accuracy vs. k
plt.figure(figsize=(8, 5))
plt.plot(list(k_range), cv_scores, marker="o")
plt.title("k-NN 5-Fold Cross-Validation Accuracy vs. k")
plt.xlabel("Number of Neighbors (k)")
plt.ylabel("Cross-Validated Accuracy")
plt.xticks(list(k_range))
plt.grid(True)
plt.tight_layout()
plt.show()
