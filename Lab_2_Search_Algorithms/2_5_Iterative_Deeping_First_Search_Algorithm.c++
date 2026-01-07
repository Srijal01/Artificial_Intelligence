//Write a program implementing Iterative Deeping First Search (IDFS) Algorithm. 
#include <iostream> 
#include <vector> 
using namespace std; 
bool DLS(int current, int goal, int limit, vector<vector<int>>& adjList, vector<bool>& visited)  
{ 
    if (current == goal)  
    { 
        cout << goal << " "; 
        return true; 
    } 
    if (limit == 0) return false; 
    visited[current] = true; 
    cout << current << " "; 
    for (int neighbor : adjList[current])  
    { 
        if (!visited[neighbor])  
        { 
            if (DLS(neighbor, goal, limit - 1, adjList, visited))  
            { 
                return true; 
            } 
        } 
    } 
    return false; 
} 
bool IDFS(int start, int goal, int maxDepth, vector<vector<int>>& adjList, int numNodes)  
{ 
    for (int depth = 0; depth <= maxDepth; ++depth)  
    { 
        vector<bool> visited(numNodes, false); 
        cout << "Depth " << depth << ": "; 
        if (DLS(start, goal, depth, adjList, visited))  
        { 
            cout << "\nGoal found at depth " << depth << endl; 
            return true; 
        } 
        cout << "\n"; 
    } 
    cout << "Goal not found within depth limit " << maxDepth << endl; 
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
    int start, goal, maxDepth; 
    cout << "Enter start node, goal node, and maximum depth: "; 
    cin >> start >> goal >> maxDepth; 
    IDFS(start, goal, maxDepth, adjList, numNodes); 
    return 0; 
} 