//Write a program implementing Breadth First Search (BFS) Algorithm. 
#include <iostream> 
#include <vector> 
#include <queue> 
using namespace std; 
void BFS(int startNode, vector<vector<int>>& adjList, int numNodes)  
{ 
    vector<bool> visited(numNodes, false);  
    queue<int> q; 
    visited[startNode] = true; 
    q.push(startNode); 
    cout << "BFS Traversal starting from node " << startNode << ": "; 
    while (!q.empty())  
    { 
        int current = q.front(); 
        q.pop(); 
        cout << current << " "; 
        for (int neighbor : adjList[current])  
        { 
            if (!visited[neighbor])  
            { 
                visited[neighbor] = true; 
                q.push(neighbor); 
            } 
        } 
    } 
    cout << endl; 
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
    int startNode; 
    cout << "Enter starting node for BFS: "; 
    cin >> startNode; 
    BFS(startNode, adjList, numNodes); 
    return 0; 
}