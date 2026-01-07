#Write program for implementing Naive Bayes. 
from collections import defaultdict 
# Step 1: Dataset 
data = [ 
    {'weather': 'Sunny', 'temp': 'Hot', 'play': 'No'}, 
    {'weather': 'Overcast', 'temp': 'Hot', 'play': 'Yes'}, 
    {'weather': 'Rainy', 'temp': 'Mild', 'play': 'Yes'}, 
    {'weather': 'Sunny', 'temp': 'Cool', 'play': 'No'}, 
    {'weather': 'Rainy', 'temp': 'Cool', 'play': 'Yes'}, 
    {'weather': 'Overcast', 'temp': 'Mild', 'play': 'Yes'} 
] 
# Step 2: Count class occurrences and feature likelihoods 
class_counts = defaultdict(int) 
feature_counts = defaultdict(lambda: defaultdict(lambda: defaultdict(int))) 
total = len(data) 
# Count frequency of each class and each feature per class 
for row in data: 
    label = row['play'] 
    class_counts[label] += 1 
    for feature in ['weather', 'temp']: 
        value = row[feature] 
        feature_counts[feature][value][label] += 1 
# Step 3: Prediction Function 
def predict(test): 
    results = {} 
    for label in class_counts: 
        # Prior probability P(Class) 
        prior = class_counts[label] / total 
        likelihood = 1 
        print(f"\nCalculating for class '{label}':") 
        print(f"P({label}) = {class_counts[label]}/{total} = {prior:.4f}") 
        for feature in test: 
            value = test[feature] 
            feature_label_count = feature_counts[feature][value][label] 
            total_label_count = class_counts[label] 
            unique_values = len(feature_counts[feature]) 
            # Apply Laplace smoothing 
            prob = (feature_label_count + 1) / (total_label_count + unique_values) 
            print(f"P({feature}={value} | {label}) = ({feature_label_count} + 1) / ({total_label_count} + 
{unique_values}) = {prob:.4f}") 
            likelihood *= prob 
        results[label] = prior * likelihood 
        print(f"Total probability for class '{label}' = {results[label]:.6f}") 
    predicted_class = max(results, key=results.get) 
    print(f"\nFinal Prediction: {predicted_class}") 
    return predicted_class 
# Step 4: Test input 
test_input = {'weather': 'Rainy', 'temp': 'Cool'} 
print("Test Input:", test_input) 
prediction = predict(test_input)