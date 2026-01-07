//Write a program implementing Best First Search (BFS) Algorithm. 
#include <iostream> 
#include <vector> 
#include <queue> 
#include <utility> 
using namespace std; 
struct CompareHeuristic  
{ 
    bool operator()(pair<int, int> a, pair<int, int> b)  
    { 
        return a.second > b.second;  
    } 
}; 
void bestFirstSearch(int start, int goal, vector<vector<int>>& adjList, vector<int>& heuristic)  
{ 
    priority_queue<pair<int, int>, vector<pair<int, int>>, CompareHeuristic> pq; 
    vector<bool> visited(adjList.size(), false); 
    pq.push({start, heuristic[start]}); 
    visited[start] = true; 
    cout << "Best First Search traversal from node " << start << " to node " << goal << ": "; 
    while (!pq.empty())  
    { 
        int current = pq.top().first; 
        pq.pop(); 
        cout << current << " "; 
        if (current == goal)  
        { 
            cout << "\nGoal node reached." << endl; 
            return; 
        } 
        for (int neighbor : adjList[current])  
        { 
            if (!visited[neighbor])  
            { 
                pq.push({neighbor, heuristic[neighbor]}); 
                visited[neighbor] = true; 
            } 
        } 
    } 
    cout << "\nGoal node not reachable." << endl; 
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
    vector<int> heuristic(numNodes); 
    cout << "Enter heuristic values for each node:\n"; 
    for (int i = 0; i < numNodes; ++i)  
    { 
        cout << "Heuristic[" << i << "]: "; 
        cin >> heuristic[i]; 
    } 
    int start, goal; 
    cout << "Enter start node and goal node: "; 
    cin >> start >> goal; 
    bestFirstSearch(start, goal, adjList, heuristic); 
    return 0; 
} 