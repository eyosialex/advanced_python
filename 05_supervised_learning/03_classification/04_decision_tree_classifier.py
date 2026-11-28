"""Step 5.3.4: Decision Tree Classifier — Entropy Stump & Iris Multi-Class Rules.

Part 1: Loan Approval Example (Entropy criterion, `max_depth=1`)
- Inspects root split feature, threshold, entropy impurity, and child nodes
- Predicts class label and class probabilities for a new customer

Part 2: Iris Flower Classification (Gini criterion, `max_depth=3`)
- Uses `train_test_split`, `classification_report`, and `export_text` to print
  human-readable if-else rules learned by the tree
"""

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree

# ==========================================
# PART 1: LOAN APPROVAL DECISION TREE
# ==========================================
data = {
    "income": [5000, 6000, 2000, 3000, 7000, 2500],
    "credit_score": [750, 800, 450, 500, 720, 480],
    "existing_debt": [0, 0, 1, 1, 0, 1],
    "loan": ["Approve", "Approve", "Reject", "Reject", "Approve", "Reject"],
}

df = pd.DataFrame(data)
print("ORIGINAL LOAN DATASET:")
print(df)

X_loan = df[["income", "credit_score", "existing_debt"]]
y_loan = df["loan"]

# Train a depth-1 decision stump using Information Gain (entropy)
loan_tree = DecisionTreeClassifier(criterion="entropy", max_depth=1, random_state=42)
loan_tree.fit(X_loan, y_loan)
print("\nLOAN TREE TRAINING COMPLETED!")

plt.figure(figsize=(12, 6))
plot_tree(
    loan_tree,
    feature_names=list(X_loan.columns),
    class_names=list(loan_tree.classes_),
    filled=True,
    rounded=True,
    fontsize=11,
)
plt.title("Decision Tree - Loan Approval Prediction")
plt.tight_layout()
plt.show()

# Inspect internal tree attributes for the root and child nodes
root_feature_index = loan_tree.tree_.feature[0]
print("\nROOT NODE INFORMATION:")
print("  Selected Feature: ", X_loan.columns[root_feature_index])
print("  Selected Threshold:", loan_tree.tree_.threshold[0])
print("  Root Entropy:      ", loan_tree.tree_.impurity[0])
print("  Root Samples:      ", loan_tree.tree_.n_node_samples[0])

print("\nCHILD NODE INFORMATION:")
for node_id in range(1, loan_tree.tree_.node_count):
    print(f"  Node {node_id} -> Entropy: {loan_tree.tree_.impurity[node_id]:.4f}, "
          f"Samples: {loan_tree.tree_.n_node_samples[node_id]}, "
          f"Class Distribution: {loan_tree.tree_.value[node_id]}")

# Predict for a new applicant
new_customer = pd.DataFrame([{
    "income": 5500,
    "credit_score": 680,
    "existing_debt": 0,
}])
prediction = loan_tree.predict(new_customer)
probabilities = loan_tree.predict_proba(new_customer)

print("\nNEW CUSTOMER:\n", new_customer)
print("LOAN PREDICTION:", prediction[0])
print("PREDICTION PROBABILITIES:")
for class_name, probability in zip(loan_tree.classes_, probabilities[0]):
    print(f"  {class_name}: {probability:.2%}")

# ==========================================
# PART 2: IRIS DATASET MULTI-CLASS TREE
# ==========================================
print("\n" + "=" * 50)
print("PART 2: IRIS MULTI-CLASS CLASSIFICATION")
print("=" * 50)

iris = load_iris()
X_iris, y_iris = iris.data, iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X_iris, y_iris, test_size=0.2, random_state=42, stratify=y_iris
)

# max_depth=3 limits tree complexity to prevent overfitting
iris_clf = DecisionTreeClassifier(criterion="gini", max_depth=3, random_state=42)
iris_clf.fit(X_train, y_train)

y_pred = iris_clf.predict(X_test)
print(f"Iris Test Accuracy: {accuracy_score(y_test, y_pred):.2f}\n")
print("Classification Report:")
print(classification_report(y_test, y_pred, target_names=iris.target_names))

print("Learned Decision Tree Rules:\n")
print(export_text(iris_clf, feature_names=list(iris.feature_names)))
