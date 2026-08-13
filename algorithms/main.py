from graph import Graph
from dijkstra import Dijkstra

# Defines a graph with 10 nodes.
graph = Graph(10)

# Prints nodes and edges.
# # print(graph.get_graph())

dijkstra = Dijkstra(graph.get_graph())
path = dijkstra.dijkstra(0, 9)

# Prints path, distances to nodes, and the total distance.
print(path)