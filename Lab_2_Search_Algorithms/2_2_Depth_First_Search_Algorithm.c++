//Write a program implementing Depth First Search (DFS) Algorithm.
#include <iostream> 
#include <vector> 
using namespace std; 
void DFS(int node, vector<vector<int>>& adjList, vector<bool>& visited)  
{ 
    visited[node] = true; 
    cout << node << " "; 
    for (int neighbor : adjList[node])  
    { 
        if (!visited[neighbor])  
        { 
            DFS(neighbor, adjList, visited); 
        } 
    } 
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
    vector<bool> visited(numNodes, false); 
    int startNode; 
    cout << "Enter starting node for DFS: "; 
    cin >> startNode; 
    cout << "DFS Traversal starting from node " << startNode << ": "; 
    DFS(startNode, adjList, visited); 
    cout << endl; 
    return 0; 
} 