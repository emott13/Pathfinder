import random


# Creates a graph with a user-chosen number of nodes.
# Each node is assigned a numeric ID.
# The graph is guaranteed to be connected, and additional
# random edges are added to make the graph more complex.
class Graph:

    def __init__(self, number_of_nodes):

        # A graph needs at least two nodes to create an edge.
        if number_of_nodes < 2:
            raise ValueError("Graph must contain at least 2 nodes.")

        # Store the number of nodes in the graph.
        self.number_of_nodes = number_of_nodes

        # Create an empty dictionary that will eventually
        # contain the nodes and their connections.
        self.graph = {}

        # Create the nodes.
        self.generate_nodes()

        # Create enough edges to guarantee that every node
        # can be reached from every other node.
        self.generate_connected_graph()

        # Add additional random edges to make the graph
        # more complex and provide multiple possible paths.
        self.add_random_edges()

    def generate_nodes(self):

        # Create numeric node IDs starting at 0.
        #
        # For example, Graph(5) creates:
        # [0, 1, 2, 3, 4]
        self.nodes = list(range(self.number_of_nodes))

        # Create an empty dictionary for each node.
        #
        # The graph will eventually look something like:
        #
        # {
        #     0: {1: 5, 3: 2},
        #     1: {0: 5, 2: 4},
        #     2: {1: 4},
        #     3: {0: 2}
        # }
        #
        # The numbers inside each node represent neighboring
        # nodes and the weights of the edges connecting them.
        self.graph = {
            node: {}
            for node in self.nodes
        }

    def generate_connected_graph(self):

        # Create a connected graph using a random spanning tree.
        #
        # A spanning tree connects every node to the graph
        # without creating unnecessary edges.
        #
        # We start with the first node already connected.
        connected_nodes = [self.nodes[0]]

        # All other nodes still need to be connected.
        unconnected_nodes = self.nodes[1:]

        # Continue until every node has been connected.
        while unconnected_nodes:

            # Pick a random node that is already connected.
            node = random.choice(connected_nodes)

            # Pick a random node that has not been connected yet.
            new_node = random.choice(unconnected_nodes)

            # Generate a random weight for the edge.
            # Dijkstra's algorithm requires edge weights to be
            # non-negative, so we use values from 1 to 10.
            weight = random.randint(1, 10)

            # Add the edge in both directions.
            #
            # For example:
            # 0 -> 3 has a weight of 5
            # 3 -> 0 also has a weight of 5
            #
            # This makes the graph undirected.
            self.graph[node][new_node] = weight
            self.graph[new_node][node] = weight

            # The new node is now connected to the graph,
            # so move it from the unconnected list to the
            # connected list.
            connected_nodes.append(new_node)
            unconnected_nodes.remove(new_node)

    def add_random_edges(self):

        # The spanning tree guarantees that the graph is connected,
        # but it only provides the minimum number of edges needed.
        #
        # This method adds additional random edges so that there
        # are multiple possible paths between nodes.
        possible_edges = []

        # Loop through every node.
        for i, node in enumerate(self.nodes):

            # Look at nodes after the current node.
            #
            # Starting at i + 1 prevents us from checking
            # the same pair of nodes twice.
            #
            # For example, we only check:
            # (0, 1)
            #
            # instead of checking both:
            # (0, 1) and (1, 0)
            for neighbor in self.nodes[i + 1:]:

                # Only add the edge as a possibility if it
                # doesn't already exist.
                if neighbor not in self.graph[node]:
                    possible_edges.append((node, neighbor))

        # Choose a random number of additional edges to add.
        #
        # This can range from 0 to every possible remaining edge.
        number_of_edges = random.randint(
            0,
            len(possible_edges)
        )

        # Randomly select the edges that will actually be added.
        edges = random.sample(
            possible_edges,
            number_of_edges
        )

        # Add each selected edge to the graph.
        for node, neighbor in edges:

            # Generate a random weight for the new edge.
            weight = random.randint(1, 10)

            # Add the edge in both directions because this
            # is an undirected graph.
            self.graph[node][neighbor] = weight
            self.graph[neighbor][node] = weight

    def get_graph(self):

        # Return the completed graph so that other classes,
        # such as Dijkstra, can use it.
        return self.graph