import pandas as pd 
import numpy as np 
from sklearn.model_selection import train_test_split 
from sklearn.preprocessing import LabelEncoder, StandardScaler 
from tensorflow.keras.models import Sequential 
from tensorflow.keras.layers import Input, Dense 
# Load the dataset (CSV file) 
df = pd.read_csv("iris.csv")  # Replace with your file name if different 
# Separate features and target 
X = df.iloc[:, :-1].values     # Features (all columns except last) 
y = df.iloc[:, -1].values      # Target (last column) 
# Encode target labels if they are strings 
le = LabelEncoder() 
y = le.fit_transform(y) 
# Normalize the features 
scaler = StandardScaler() 
X = scaler.fit_transform(X) 
# Split into training and test sets 
X_train, X_test, y_train, y_test = train_test_split( 
    X, y, test_size=0.2, random_state=42 
) 
# Build the ANN model 
model = Sequential([ 
    Input(shape=(X.shape[1],)),         # Fixed Input layer 
    Dense(10, activation='relu'),       # Hidden layer 1 
    Dense(8, activation='relu'),        # Hidden layer 2 
    Dense(len(np.unique(y)), activation='softmax')  # Output layer 
 
]) 
# Compile the model 
model.compile( 
    optimizer='adam', 
    loss='sparse_categorical_crossentropy', 
    metrics=['accuracy'] 
) 
# Train the model 
model.fit(X_train, y_train, epochs=50, batch_size=5, verbose=1) 
# Evaluate the model on test data 
loss, accuracy = model.evaluate(X_test, y_test) 
print(f"\nTest Accuracy: {accuracy:.2f}") 