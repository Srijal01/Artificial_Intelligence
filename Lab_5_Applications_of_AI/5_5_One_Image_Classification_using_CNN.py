import tensorflow as tf 
from tensorflow.keras import layers, models 
import matplotlib.pyplot as plt 
import numpy as np 
# Load CIFAR-10 dataset 
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.cifar10.load_data() 
# Normalize pixel values 
x_train, x_test = x_train / 255.0, x_test / 255.0 
# Class names 
class_names = ['airplane', 'automobile', 'bird', 'cat', 'deer', 'dog', 'frog', 'horse', 'ship', 'truck'] 
# Simple CNN Model 
model = models.Sequential([ 
    layers.Conv2D(32, (3, 3), activation='relu', input_shape=(32, 32, 3)), 
    layers.MaxPooling2D((2, 2)), 
    layers.Conv2D(64, (3, 3), activation='relu'), 
    layers.MaxPooling2D((2, 2)),   
    layers.Flatten(), 
    layers.Dense(64, activation='relu'), 
    layers.Dense(10, activation='softmax') 
]) 
# Compile the model 
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy']) 
# Train the model (fast!) 
model.fit(x_train, y_train, epochs=10, batch_size=64, validation_data=(x_test, y_test)) 
# Evaluate model 
test_loss, test_acc = model.evaluate(x_test, y_test, verbose=2) 
print("\nTest accuracy:", test_acc) 
# Predict on test set 
predictions = model.predict(x_test) 
# Plotting function 
def plot_image(i, predictions_array, true_label, img): 
    true_label = int(true_label[i]) 
    plt.grid(False) 
    plt.xticks([]) 
    plt.yticks([]) 
    plt.imshow(img[i]) 
    predicted_label = np.argmax(predictions_array[i]) 
    color = 'blue' if predicted_label == true_label else 'red' 
    plt.xlabel(f"{class_names[predicted_label]} ({class_names[true_label]})", color=color) 
# Show first 10 predictions 
plt.figure(figsize=(12, 6)) 
for i in range(10): 
    plt.subplot(2, 5, i+1) 
    plot_image(i, predictions, y_test, x_test) 
plt.tight_layout() 
plt.show()