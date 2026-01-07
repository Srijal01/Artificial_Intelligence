//Write a program implementing Min Max Search Algorithm.
#include <iostream> 
#include <vector> 
#include <algorithm> 
#include <cmath> 
using namespace std; 
int minimax(int depth, int nodeIndex, bool isMax, const vector<int>& scores, int height)  
{ 
    cout << "Visiting node at depth " << depth << " | Index: " << nodeIndex << " | Player: " << (isMax ? "Max" : "Min") << endl; 
    if (depth == height)  
    { 
        cout << "Leaf node reached: returning score " << scores[nodeIndex] << "\n"; 
        return scores[nodeIndex]; 
    } 
    int left = minimax(depth + 1, nodeIndex * 2, !isMax, scores, height); 
    int right = minimax(depth + 1, nodeIndex * 2 + 1, !isMax, scores, height); 
    int best = isMax ? max(left, right) : min(left, right); 
    cout << "Returning " << best << " from nodeIndex " << nodeIndex << " at depth " << depth << " (" << (isMax ? "Max" : "Min") << ")\n"; 
    return best; 
} 
int main()  
{ 
    vector<int> scores = {3, 5, 6, 9, 1, 2, 0, -1}; 
    int height = log2(scores.size()); 
    cout << "=== Minimax Process ===\n"; 
    int bestScore = minimax(0, 0, true, scores, height); 
    cout << "\nOptimal value (Best for MAX): " << bestScore << endl; 
    return 0; 
} 