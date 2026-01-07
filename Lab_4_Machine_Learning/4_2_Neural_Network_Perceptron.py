#Write program for implementing Neural Networks for realization of AND, OR gates. (Perceptron) 
# Perceptron to learn logic gates: AND, OR 
# Step activation function 
def step_function(x): 
    return 1 if x >= 0 else 0 
# Perceptron class 
class Perceptron: 
    def __init__(self, input_size, learning_rate=0.1): 
        self.weights = [0.0] * input_size 
        self.bias = 0.0 
        self.lr = learning_rate 
    def predict(self, inputs): 
        total = sum(w * x for w, x in zip(self.weights, inputs)) + self.bias 
        return step_function(total) 
    def train(self, training_data, epochs=10): 
        for _ in range(epochs): 
            for inputs, target in training_data: 
                prediction = self.predict(inputs) 
                error = target - prediction 
                self.weights = [w + self.lr * error * x for w, x in zip(self.weights, inputs)] 
                self.bias += self.lr * error 
# Logic gate training and testing 
def run_gate(name, data): 
    print(f"\n{name} Gate Training") 
    perceptron = Perceptron(input_size=2) 
    perceptron.train(data, epochs=10) 
    print(f"Final Weights: {perceptron.weights}, Bias: {perceptron.bias:.2f}") 
    print(f"{name} Gate Results:") 
    for inputs, _ in data: 
        print(f"{inputs} => {perceptron.predict(inputs)}") 
# Data for gates 
and_data = [([0,0],0), ([0,1],0), ([1,0],0), ([1,1],1)] 
or_data  = [([0,0],0), ([0,1],1), ([1,0],1), ([1,1],1)] 
# Run both gates 
run_gate("AND", and_data) 
run_gate("OR", or_data)