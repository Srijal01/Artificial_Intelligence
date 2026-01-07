//Write a program implementing Depth Limited Search (DLS) Algorithm. 
#include <iostream> 
#include <vector> 
using namespace std; 
bool DLS(int current, int goal, int limit, vector<vector<int>>& adjList, vector<bool>& visited)  
{ 
    if (current == goal)  
    { 
        cout << current << " "; 
        return true; 
    } 
    if (limit <= 0) 
        return false; 
    visited[current] = true; 
    cout << current << " "; 
    for (int neighbor : adjList[current])  
    { 
        if (!visited[neighbor])  
        { 
            if (DLS(neighbor, goal, limit - 1, adjList, visited)) 
                return true; 
        } 
    } 
    return false; 
} 
int main()  
{ 
    int numNodes, numEdges; 
    cout << "Enter number of nodes and edges: "; 
    cin >> numNodes >> numEdges; 
    vector<vector<int>> adjList(numNodes); 
    cout << "Enter edges (format: u v for edge from u to v):\n"; 
    for (int i = 0; i < numEdges; ++i)  
    { 
        int u, v; 
        cin >> u >> v; 
        adjList[u].push_back(v); 
        adjList[v].push_back(u);  
    } 
    int start, goal, limit; 
    cout << "Enter start node, goal node, and depth limit: "; 
    cin >> start >> goal >> limit; 
    vector<bool> visited(numNodes, false); 
    cout << "DLS Traversal (limited to depth " << limit << "): "; 
    if (!DLS(start, goal, limit, adjList, visited)) 
        cout << "\nGoal node not reachable within depth limit."; 
    cout << endl; 
    return 0; 
} 