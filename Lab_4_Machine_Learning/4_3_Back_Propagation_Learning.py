#Write program for implementing Back-propagation Learning.
import numpy as np 
# Sigmoid activation and derivative 
def sigmoid(x): 
    return 1 / (1 + np.exp(-x)) 
def sigmoid_derivative(x): 
    return x * (1 - x) 
# XOR input and output 
X = np.array([ 
    [0, 0], 
    [0, 1], 
    [1, 0], 
    [1, 1] 
]) 
y = np.array([[0], [1], [1], [0]]) 
# Seed for reproducibility 
np.random.seed(1) 
# Initialize weights randomly: 2 inputs, 2 hidden neurons, 1 output 
input_layer_size = 2 
hidden_layer_size = 2 
output_layer_size = 1 
# Weights 
w1 = 2 * np.random.rand(input_layer_size, hidden_layer_size) - 1 
w2 = 2 * np.random.rand(hidden_layer_size, output_layer_size) - 1 
# Learning rate 
lr = 0.5 
# Training loop 
for epoch in range(10000): 
    # Forward pass 
    z1 = np.dot(X, w1) 
    a1 = sigmoid(z1) 
    z2 = np.dot(a1, w2) 
    a2 = sigmoid(z2) 
    # Backward pass 
    error = y - a2 
    d2 = error * sigmoid_derivative(a2) 
    d1 = d2.dot(w2.T) * sigmoid_derivative(a1) 
    # Update weights 
    w2 += a1.T.dot(d2) * lr 
    w1 += X.T.dot(d1) * lr 
    # Optional: print loss every 2000 epochs 
    if epoch % 2000 == 0: 
        loss = np.mean(np.square(error)) 
        print(f"Epoch {epoch} Loss: {loss:.4f}") 
# Final predictions 
print("\nFinal Predictions after Training:") 
for i in range(4): 
    z1 = np.dot(X[i], w1) 
    a1 = sigmoid(z1) 
    z2 = np.dot(a1, w2) 
    a2 = sigmoid(z2) 
    print(f"Input: {X[i]} => Predicted Output: {a2.round()[0]}")