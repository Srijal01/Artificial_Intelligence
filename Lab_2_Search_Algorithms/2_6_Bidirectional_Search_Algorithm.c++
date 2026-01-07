//Write a program implementing Bidirectional Search Algorithm.
#include <iostream> 
#include <vector> 
#include <queue> 
#include <unordered_set> 
using namespace std; 
bool isIntersectionFound(unordered_set<int>& frontVisited, unordered_set<int>& backVisited, int& intersectNode)  
{ 
    for (int node : frontVisited)  
    { 
        if (backVisited.find(node) != backVisited.end())  
        { 
            intersectNode = node; 
            return true; 
        } 
    } 
    return false; 
} 
bool bidirectionalSearch(vector<vector<int>>& adjList, int start, int goal, int numNodes)  
{ 
    if (start == goal)  
    { 
        cout << "Start is the same as goal: " << start << endl; 
        return true; 
    } 
    vector<bool> visitedFromStart(numNodes, false); 
    vector<bool> visitedFromGoal(numNodes, false); 
    unordered_set<int> frontierStart, frontierGoal; 
    queue<int> qStart, qGoal; 
    qStart.push(start); 
    qGoal.push(goal); 
    visitedFromStart[start] = true; 
    visitedFromGoal[goal] = true; 
    frontierStart.insert(start); 
    frontierGoal.insert(goal); 
    int intersectNode = -1; 
    while (!qStart.empty() && !qGoal.empty())  
    { 
        int sizeStart = qStart.size(); 
        while (sizeStart--)  
        { 
            int current = qStart.front(); 
            qStart.pop(); 
            for (int neighbor : adjList[current])  
            { 
                if (!visitedFromStart[neighbor])  
                { 
                    visitedFromStart[neighbor] = true; 
                    qStart.push(neighbor); 
                    frontierStart.insert(neighbor); 
                } 
            } 
        } 
        int sizeGoal = qGoal.size(); 
        while (sizeGoal--)  
        { 
            int current = qGoal.front(); 
            qGoal.pop(); 
            for (int neighbor : adjList[current])  
            { 
                if (!visitedFromGoal[neighbor])  
                { 
                    visitedFromGoal[neighbor] = true; 
                    qGoal.push(neighbor); 
                    frontierGoal.insert(neighbor); 
                } 
            } 
        } 
        if (isIntersectionFound(frontierStart, frontierGoal, intersectNode))  
        { 
            cout << "Path found! Frontiers met at node: " << intersectNode << endl; 
            return true; 
        } 
    } 
    cout << "No path found between start and goal." << endl; 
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
    int start, goal; 
    cout << "Enter start node and goal node: "; 
    cin >> start >> goal; 
    bidirectionalSearch(adjList, start, goal, numNodes); 
    return 0; 
} 