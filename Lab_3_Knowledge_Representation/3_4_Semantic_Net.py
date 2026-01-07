#Write programs for illustrating the concepts knowledge representation systems semantic nets (using concepts of graph). 
import networkx as nx 
import matplotlib.pyplot as plt 
# Create a directed graph 
G = nx.DiGraph() 
# Add nodes (concepts/objects) 
G.add_node("Animal") 
G.add_node("Bird") 
G.add_node("Canary") 
G.add_node("Penguin") 
G.add_node("Fish") 
G.add_node("Robin") 
# Add relationships (edges) 
G.add_edge("Bird", "Animal", relation="is-a") 
G.add_edge("Canary", "Bird", relation="is-a") 
G.add_edge("Penguin", "Bird", relation="is-a") 
G.add_edge("Robin", "Bird", relation="is-a") 
G.add_edge("Fish", "Animal", relation="is-a") 
G.add_edge("Penguin", "cannot", relation="fly") 
G.add_edge("Canary", "can", relation="sing") 
# Print all 'is-a' relationships 
print("Is-a relationships:") 
for u, v, d in G.edges(data=True): 
    if d['relation'] == "is-a": 
        print(f"{u} is a {v}") 
# Visualize the semantic net 
pos = nx.spring_layout(G) 
edge_labels = nx.get_edge_attributes(G, 'relation') 
plt.figure(figsize=(8, 6)) 
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000, font_size=10, font_weight='bold', 
arrows=True) 
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels) 
plt.title("Semantic Net - Knowledge Representation") 
plt.show()