//Write a program implementing Hill Climbing Search Algorithm. 
#include <iostream> 
#include <vector> 
#include <algorithm> 
using namespace std; 
void hillClimbing(int start, int goal, vector<vector<pair<int, int>>>& graph, vector<int>& heuristic)  
{ 
    int current = start; 
    vector<bool> visited(graph.size(), false); 
    visited[current] = true; 
    cout << "Path: " << current << " "; 
    while (current != goal)  
    { 
        int nextNode = -1; 
        int minHeuristic = heuristic[current]; 
        for (auto& neighbor : graph[current])  
        { 
            int node = neighbor.first; 
            if (!visited[node] && heuristic[node] < minHeuristic)  
            { 
                minHeuristic = heuristic[node]; 
                nextNode = node; 
            } 
        } 
        if (nextNode == -1)  
        { 
            cout << "\nNo better neighbor found. Reached local maximum.\n"; 
            return; 
        } 
        current = nextNode; 
        visited[current] = true; 
        cout << "-> " << current << " "; 
    } 
    cout << "\nGoal reached!\n"; 
} 
int main()  
{ 
    int numNodes, numEdges; 
    cout << "Enter number of nodes and edges: "; 
    cin >> numNodes >> numEdges; 
    vector<vector<pair<int, int>>> graph(numNodes); 
    cout << "Enter edges (u v cost):\n"; 
    for (int i = 0; i < numEdges; ++i)  
    { 
        int u, v, cost; 
        cin >> u >> v >> cost; 
        graph[u].push_back({v, cost}); 
        graph[v].push_back({u, cost});  
    } 
    vector<int> heuristic(numNodes); 
    cout << "Enter heuristic values:\n"; 
    for (int i = 0; i < numNodes; ++i)  
    { 
        cout << "Heuristic[" << i << "]: "; 
        cin >> heuristic[i]; 
    } 
    int start, goal; 
    cout << "Enter start and goal nodes: "; 
    cin >> start >> goal; 
    hillClimbing(start, goal, graph, heuristic); 
    return 0; 
} 