//Write a program implementing Uniform Cost Search (UCS) Algorithm.
#include <iostream> 
#include <vector> 
#include <queue> 
#include <utility> 
#include <climits> 
using namespace std; 
void UniformCostSearch(int start, int goal, vector<vector<pair<int, int>>>& adjList, int numNodes)  
{ 
    vector<int> cost(numNodes, INT_MAX);  
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq; 
    cost[start] = 0; 
    pq.push({0, start});  
    while (!pq.empty())  
    { 
        int currentCost = pq.top().first; 
        int currentNode = pq.top().second; 
        pq.pop(); 
        if (currentNode == goal)  
        { 
            cout << "Minimum cost from node " << start << " to node " << goal << " is: " << currentCost << endl; 
            return; 
        } 
        for (auto& neighbor : adjList[currentNode])  
        { 
            int nextNode = neighbor.first; 
            int edgeCost = neighbor.second; 
            if (cost[nextNode] > currentCost + edgeCost)  
            { 
                cost[nextNode] = currentCost + edgeCost; 
                pq.push({cost[nextNode], nextNode}); 
            } 
        } 
    } 
    cout << "No path found from node " << start << " to node " << goal << "." << endl; 
} 
int main()  
{ 
    int numNodes, numEdges; 
    cout << "Enter number of nodes and edges: "; 
    cin >> numNodes >> numEdges; 
    vector<vector<pair<int, int>>> adjList(numNodes); 
    cout << "Enter edges in the format: u v cost\n"; 
    for (int i = 0; i < numEdges; ++i)  
    { 
        int u, v, cost; 
        cin >> u >> v >> cost; 
        adjList[u].push_back({v, cost}); 
        adjList[v].push_back({u, cost});  
    } 
    int start, goal; 
    cout << "Enter start node and goal node: "; 
    cin >> start >> goal; 
    UniformCostSearch(start, goal, adjList, numNodes); 
    return 0; 
}
