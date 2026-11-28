"""Step 5.3.5: Random Forest Classifier — Ensemble Bagging & Feature Subsampling.

Demonstrates how a Random Forest combines multiple Decision Trees (`n_estimators=5`):
- Each tree is trained on a bootstrap sample (`bootstrap=True`)
- Each split considers only a random subset of features (`max_features=2`)
- Final prediction aggregates votes/probabilities across all trees in the forest
"""

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import plot_tree

# 1. Create the loan dataset
data = {
    "income": [5000, 6000, 2000, 3000, 7000, 2500],
    "credit_score": [750, 800, 450, 500, 720, 480],
    "existing_debt": [0, 0, 1, 1, 0, 1],
    "loan": ["Approve", "Approve", "Reject", "Reject", "Approve", "Reject"],
}
df = pd.DataFrame(data)
X = df[["income", "credit_score", "existing_debt"]]
y = df["loan"]

# 2. Build and train a 5-tree Random Forest
forest = RandomForestClassifier(
    n_estimators=5,
    criterion="entropy",
    max_features=2,
    bootstrap=True,
    random_state=42,
)
forest.fit(X, y)
print("Random Forest training completed with", len(forest.estimators_), "trees!")

# 3. Visualize each tree in the ensemble
for i, tree in enumerate(forest.estimators_):
    plt.figure(figsize=(10, 5))
    plot_tree(
        tree,
        feature_names=list(X.columns),
        class_names=list(forest.classes_),
        filled=True,
        rounded=True,
    )
    plt.title(f"Random Forest - Decision Tree {i + 1}")
    plt.tight_layout()
    plt.show()

# 4. Inspect each tree's root split
print("\nRoot Split per Tree:")
for i, tree in enumerate(forest.estimators_):
    feature_index = tree.tree_.feature[0]
    threshold = tree.tree_.threshold[0]
    if feature_index >= 0:
        print(f"  Tree {i + 1}: {X.columns[feature_index]} <= {threshold:.2f}")
    else:
        print(f"  Tree {i + 1}: Leaf node (no split)")

# 5. Predict on a new customer (comparing individual tree votes vs. ensemble)
new_customer = pd.DataFrame([{
    "income": 660,
    "credit_score": 890,
    "existing_debt": 0,
}])

print("\nIndividual Tree Predictions (predict uses integer class indices):")
for i, tree in enumerate(forest.estimators_):
    pred_idx = int(tree.predict(new_customer.to_numpy())[0])
    print(f"  Tree {i + 1}: {forest.classes_[pred_idx]}")

final_prediction = forest.predict(new_customer)
probabilities = forest.predict_proba(new_customer)

print("\nFinal Random Forest Prediction (Majority Vote):", final_prediction[0])
print("Ensemble Prediction Probabilities:")
for class_name, probability in zip(forest.classes_, probabilities[0]):
    print(f"  {class_name}: {probability:.2%}")
