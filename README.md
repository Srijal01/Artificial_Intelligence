# Artificial Intelligence Lab Programs

This repository contains implementations of various Artificial Intelligence concepts and algorithms organized into 5 lab sessions.

## Table of Contents
- [Lab 1: Intelligent Agents](#lab-1-intelligent-agents)
- [Lab 2: Search Algorithms](#lab-2-search-algorithms)
- [Lab 3: Knowledge Representation](#lab-3-knowledge-representation)
- [Lab 4: Machine Learning](#lab-4-machine-learning)
- [Lab 5: Applications of AI](#lab-5-applications-of-ai)

---

## Lab 1: Intelligent Agents

### Questions:
1. **Write programs for implementing simple intelligent agents.**
   - Implement different types of agents:
     - Simple Reflex Agent
     - Model-Based Reflex Agent
     - Goal-Based Agent
     - Utility-Based Agent
     - Learning Agent

**Implementation:** [IA.py](Lab_1_Intelligent_Agents/IA.py)

---

## Lab 2: Search Algorithms

### Questions:

1. **Write a program to implement Breadth First Search (BFS) Algorithm.**
   - Implement BFS for graph traversal
   - Find shortest path in unweighted graphs
   
   **Implementation:** [2_1_Breadth_First_Search_Algorithm.c++](Lab_2_Search_Algorithms/2_1_Breadth_First_Search_Algorithm.c++)

2. **Write a program to implement Depth First Search (DFS) Algorithm.**
   - Implement DFS for graph traversal
   - Explore all branches of search space
   
   **Implementation:** [2_2_Depth_First_Search_Algorithm.c++](Lab_2_Search_Algorithms/2_2_Depth_First_Search_Algorithm.c++)

3. **Write a program to implement Uniform Cost Search (UCS) Algorithm.**
   - Find minimum cost path
   - Handle weighted edges in graphs
   
   **Implementation:** [2_3_Uniform_Cost_Search_Algorithm.c++](Lab_2_Search_Algorithms/2_3_Uniform_Cost_Search_Algorithm.c++)

4. **Write a program to implement Depth Limited Search Algorithm.**
   - DFS with depth restriction
   - Prevent infinite loops in infinite search spaces
   
   **Implementation:** [2_4_Depth_Limited_Search_Algorithm.c++](Lab_2_Search_Algorithms/2_4_Depth_Limited_Search_Algorithm.c++)

5. **Write a program to implement Iterative Deepening First Search (IDDFS) Algorithm.**
   - Combine benefits of BFS and DFS
   - Memory efficient depth-first search
   
   **Implementation:** [2_5_Iterative_Deeping_First_Search_Algorithm.c++](Lab_2_Search_Algorithms/2_5_Iterative_Deeping_First_Search_Algorithm.c++)

6. **Write a program to implement Bidirectional Search Algorithm.**
   - Search from both start and goal simultaneously
   - Reduce search complexity
   
   **Implementation:** [2_6_Bidirectional_Search_Algorithm.c++](Lab_2_Search_Algorithms/2_6_Bidirectional_Search_Algorithm.c++)

7. **Write a program to implement Best First Search Algorithm.**
   - Greedy approach using heuristic function
   - Informed search strategy
   
   **Implementation:** [2_7_Best_First_Search_Algorithm.c++](Lab_2_Search_Algorithms/2_7_Best_First_Search_Algorithm.c++)

8. **Write a program to implement A* (A-Star) Search Algorithm.**
   - Optimal pathfinding algorithm
   - Use both cost and heuristic function
   
   **Implementation:** [2_8_A_Star_Search_Algorithm.c++](Lab_2_Search_Algorithms/2_8_A_Star_Search_Algorithm.c++)

9. **Write a program to implement Hill Climbing Search Algorithm.**
   - Local search algorithm
   - Optimization technique
   
   **Implementation:** [2_9_Hill_Climbing_Search_Algorithm.c++](Lab_2_Search_Algorithms/2_9_Hill_Climbing_Search_Algorithm.c++)

10. **Write a program to implement Min-Max Search Algorithm.**
    - Game tree search for adversarial problems
    - Two-player zero-sum games
    
    **Implementation:** [2_10_Min_Max_Search_Algorithm.c++](Lab_2_Search_Algorithms/2_10_Min_Max_Search_Algorithm.c++)

---

## Lab 3: Knowledge Representation

### Questions:

1. **Write programs for illustrating the concepts of knowledge representation systems: Rule-Based (program with if-then rules).**
   - Implement a basic medical diagnosis system
   - Use if-then rules for decision making
   
   **Implementation:** [3_1_Basic_Medical_Diagnosis_System.py](Lab_3_Knowledge_Representation/3_1_Basic_Medical_Diagnosis_System.py)

2. **Write programs for illustrating the concepts of knowledge representation systems using Prolog:**
   
   a. **Family Relationship System**
      - Define family relationships using facts and rules
      
      **Implementation:** [3_2_1_Family_Relationship.pl](Lab_3_Knowledge_Representation/3_2_Prolog/3_2_1_Family_Relationship.pl)
   
   b. **Friends of Friends**
      - Implement social network relationships
      
      **Implementation:** [3_2_2_Friends_of_friends.pl](Lab_3_Knowledge_Representation/3_2_Prolog/3_2_2_Friends_of_friends.pl)
   
   c. **Medical Diagnosis System**
      - Expert system for disease diagnosis
      
      **Implementation:** [3_2_3_Medical_Diagnosis.pl](Lab_3_Knowledge_Representation/3_2_Prolog/3_2_3_Medical_Diagnosis.pl)
   
   d. **Path Implementation**
      - Graph traversal and path finding
      
      **Implementation:** [3_2_4_Path_Implementation.pl](Lab_3_Knowledge_Representation/3_2_Prolog/3_2_4_Path_Implementation.pl)
   
   e. **Factorial Calculation**
      - Recursive factorial computation
      
      **Implementation:** [3_2_5_Factorial.pl](Lab_3_Knowledge_Representation/3_2_Prolog/3_2_5_Factorial.pl)
   
   f. **Fibonacci Series**
      - Generate Fibonacci sequence
      
      **Implementation:** [3_2_6_Fibonacci.pl](Lab_3_Knowledge_Representation/3_2_Prolog/3_2_6_Fibonacci.pl)
   
   g. **Multiplication Table**
      - Generate multiplication tables
      
      **Implementation:** [3_2_7_Multiplication_Table.pl](Lab_3_Knowledge_Representation/3_2_Prolog/3_2_7_Multiplication_Table.pl)
   
   h. **Mahabharat Knowledge Base**
      - Mythological relationships and queries
      
      **Implementation:** [3_2_8_Mahabharat.pl](Lab_3_Knowledge_Representation/3_2_Prolog/3_2_8_Mahabharat.pl)

3. **Write programs for illustrating the concepts of knowledge representation systems: Frames.**
   - Object-oriented knowledge representation
   - Hierarchical structure with inheritance
   
   **Implementation:** [3_3_Knowledge_Representation_Systems_Frames.py](Lab_3_Knowledge_Representation/3_3_Knowledge_Representation_Systems_Frames.py)

4. **Write programs for illustrating the concepts of knowledge representation systems: Semantic Networks.**
   - Graph-based knowledge representation
   - Nodes represent concepts, edges represent relationships
   
   **Implementation:** [3_4_Semantic_Net.py](Lab_3_Knowledge_Representation/3_4_Semantic_Net.py)

---

## Lab 4: Machine Learning

### Questions:

1. **Write program for implementing Naive Bayes Classifier.**
   - Probabilistic classifier based on Bayes' theorem
   - Predict class labels based on feature probabilities
   
   **Implementation:** [4_1_Naive_Bayes.py](Lab_4_Machine_Learning/4_1_Naive_Bayes.py)

2. **Write program for implementing Neural Network (Perceptron).**
   - Single-layer neural network
   - Binary classification using linear separator
   
   **Implementation:** [4_2_Neural_Network_Perceptron.py](Lab_4_Machine_Learning/4_2_Neural_Network_Perceptron.py)

3. **Write program for implementing Back Propagation Learning Algorithm.**
   - Multi-layer neural network training
   - Gradient descent optimization
   
   **Implementation:** [4_3_Back_Propagation_Learning.py](Lab_4_Machine_Learning/4_3_Back_Propagation_Learning.py)

4. **Write program for implementing K-Nearest Neighbors (KNN) Algorithm.**
   - Instance-based learning algorithm
   - Classification based on nearest neighbors
   
   **Implementation:** [4_4_KNN.py](Lab_4_Machine_Learning/4_4_KNN.py)

5. **Write program for implementing Linear Regression.**
   - Supervised learning for continuous value prediction
   - Find best-fit line for data points
   
   **Implementation:** [4_5_Linear_Regression.py](Lab_4_Machine_Learning/4_5_Linear_Regression.py)

---

## Lab 5: Applications of AI

### Questions:

1. **Write program for implementing Natural Language Processing (NLP).**
   - Text processing and analysis
   - Tokenization, stemming, sentiment analysis
   
   **Implementation:** [5_1_Natural_Language_Processing.py](Lab_5_Applications_of_AI/5_1_Natural_Language_Processing.py)

2. **Write programs for implementing Expert Systems:**
   
   a. **Health Diagnosis Expert System**
      - Medical diagnosis based on symptoms
      
      **Implementation:** [5_2_1_Health_Diagnosis.py](Lab_5_Applications_of_AI/5_2_Expert_Systems/5_2_1_Health_Diagnosis.py)
   
   b. **Weather Forecasting Expert System**
      - Predict weather conditions
      
      **Implementation:** [5_2_2_Weather_Forecasting.py](Lab_5_Applications_of_AI/5_2_Expert_Systems/5_2_2_Weather_Forecasting.py)
   
   c. **Home Energy Advisor Expert System**
      - Energy consumption recommendations
      
      **Implementation:** [5_2_3_Home_Energy_Advisor.py](Lab_5_Applications_of_AI/5_2_Expert_Systems/5_2_3_Home_Energy_Advisor.py)
   
   d. **Car Troubleshooting Expert System**
      - Diagnose vehicle problems
      
      **Implementation:** [5_2_4_Car_Troubleshooting_Expert_System.py](Lab_5_Applications_of_AI/5_2_Expert_Systems/5_2_4_Car_Troubleshooting_Expert_System.py)
   
   e. **Mobile Phone Recommender Expert System**
      - Recommend phones based on user preferences
      
      **Implementation:** [5_2_5_Mobile_Phone_Recommender.py](Lab_5_Applications_of_AI/5_2_Expert_Systems/5_2_5_Mobile_Phone_Recommender.py)

3. **Write program for implementing Chatbot.**
   - Conversational AI system
   - Natural language understanding and response generation
   
   **Implementation:** [5_3_Chatbot.py](Lab_5_Applications_of_AI/5_3_Chatbot.py)

4. **Write program for implementing Artificial Neural Network (ANN).**
   - Deep learning model
   - Multi-layer neural network for complex patterns
   
   **Implementation:** [5_4_ANN.py](Lab_5_Applications_of_AI/5_4_ANN.py)

5. **Write program for implementing Image Classification using Convolutional Neural Network (CNN).**
   - Deep learning for computer vision
   - Image recognition and classification
   
   **Implementation:** [5_5_One_Image_Classification_using_CNN.py](Lab_5_Applications_of_AI/5_5_One_Image_Classification_using_CNN.py)

---
