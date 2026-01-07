#Write program for implementing KNN. 
import numpy as np 
import matplotlib.pyplot as plt 
from sklearn import datasets 
from sklearn.model_selection import train_test_split 
from sklearn.preprocessing import StandardScaler 
from sklearn.neighbors import KNeighborsClassifier 
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score 
# 1. Load dataset 
digits = datasets.load_digits() 
X = digits.data 
y = digits.target 
# 2. Show sample digits using subplots (no blank figures) 
fig, axes = plt.subplots(1, 4, figsize=(10, 3)) 
for i in range(4): 
    axes[i].imshow(digits.images[i], cmap='gray') 
    axes[i].set_title(f"Label: {digits.target[i]}") 
    axes[i].axis('off') 
plt.tight_layout() 
plt.show() 
# 3. Train-test split 
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) 
# 4. Normalize features 
scaler = StandardScaler() 
X_train = scaler.fit_transform(X_train) 
X_test = scaler.transform(X_test) 
# 5. KNN classifier 
knn = KNeighborsClassifier(n_neighbors=3)  # Try different values like 3, 5, 7 
knn.fit(X_train, y_train) 
# 6. Predict 
y_pred = knn.predict(X_test) 
# 7. Evaluation 
print("Confusion Matrix:") 
print(confusion_matrix(y_test, y_pred)) 
print("\nClassification Report:") 
print(classification_report(y_test, y_pred)) 
print("Accuracy Score:", accuracy_score(y_test, y_pred)) 