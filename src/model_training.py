import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.model_selection import GridSearchCV
import matplotlib.pyplot as plt
import numpy as np
from sklearn.model_selection import cross_val_score


file_path = r"C:\projects\Brain_Metastasis_AI\Brain_Metastasis_AI\data\processed\clean_methylation.csv"

data = pd.read_csv(file_path)

print("Dataset loaded for training.")
print("Shape:", data.shape)
print(data.head())
# Target variable
y = data["metastasis_risk"]

# Features
X = data.drop(columns=["metastasis_risk"])

# Select top important features
selector = SelectKBest(score_func=f_classif, k=500)
X = selector.fit_transform(X, y)

print("Reduced feature shape:", X.shape)


print("\nFeatures shape:", X.shape)
print("Target shape:", y.shape)
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("\nTraining samples:", X_train.shape)
print("Testing samples:", X_test.shape)

print("\nOptimizing Random Forest...")

param_grid = {
    'n_estimators': [100, 200],
    'max_depth': [10, 20, None],
    'min_samples_split': [2, 5]
}

rf = RandomForestClassifier(random_state=42)

grid_search = GridSearchCV(
    rf,
    param_grid,
    cv=3,
    scoring='accuracy',
    n_jobs=-1
)

grid_search.fit(X_train, y_train)

model = grid_search.best_estimator_

print("Best Parameters:", grid_search.best_params_)

y_pred = model.predict(X_test)

print("\nPredictions complete.")
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))
model_path = r"C:\projects\Brain_Metastasis_AI\Brain_Metastasis_AI\models\brain_metastasis_rf.pkl"

joblib.dump(model, model_path)

print("\nModel saved at:")
print(model_path)
importances = model.feature_importances_

indices = np.argsort(importances)[-20:]

plt.figure()
plt.title("Top 20 Important Features")
plt.barh(range(len(indices)), importances[indices])
plt.xlabel("Importance")
plt.ylabel("Feature Index")
plt.show()

scores = cross_val_score(model, X, y, cv=5)

print("Cross-validation accuracy:", scores.mean())
threshold = np.percentile(data.mean(axis=1), 75)

data['metastasis_risk'] = (
    data.mean(axis=1) > threshold
).astype(int)



