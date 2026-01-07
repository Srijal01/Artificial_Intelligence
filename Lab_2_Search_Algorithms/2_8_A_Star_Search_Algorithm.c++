//Write a program implementing A* Search Algorithm.
#include <iostream> 
#include <vector> 
#include <queue> 
#include <algorithm> 
#include <climits> 
using namespace std; 
struct Node { 
    int id; 
    int gCost; 
    int hCost; 
    int f() const  
    {  
        return gCost + hCost;  
    } 
    bool operator>(const Node& other) const  
    { 
        return f() > other.f(); 
    } 
}; 
void aStarSearch(int start, int goal, vector<vector<pair<int, int>>>& graph, vector<int>& heuristic, int numNodes)  
{ 
    priority_queue<Node, vector<Node>, greater<Node>> openList; 
    vector<int> gCost(numNodes, INT_MAX); 
    vector<int> parent(numNodes, -1); 
    gCost[start] = 0; 
    openList.push({start, 0, heuristic[start]}); 
    while (!openList.empty())  
    { 
        Node current = openList.top(); 
        openList.pop(); 
        if (current.id == goal)  
        { 
            cout << "Path found with total cost: " << current.f() << "\nPath: "; 
            vector<int> path; 
            for (int at = goal; at != -1; at = parent[at]) 
                path.push_back(at); 
            reverse(path.begin(), path.end()); 
            for (int node : path) 
                cout << node << " "; 
            cout << endl; 
            return; 
        } 
        for (auto& neighbor : graph[current.id])  
        { 
            int next = neighbor.first; 
            int edgeCost = neighbor.second; 
            int newCost = gCost[current.id] + edgeCost; 
            if (newCost < gCost[next])  
            { 
                gCost[next] = newCost; 
                parent[next] = current.id; 
                openList.push({next, newCost, heuristic[next]}); 
            } 
        } 
    } 
    cout << "No path found from " << start << " to " << goal << ".\n"; 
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
    aStarSearch(start, goal, graph, heuristic, numNodes); 
    return 0; 
}