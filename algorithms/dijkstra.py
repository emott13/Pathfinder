from heapq import heappop, heappush
from math import inf


class Dijkstra:
    def __init__(self, graph):
        # Store the graph that was passed into the class.
        self.graph = graph

    def dijkstra(self, start, end):
        # Create a dictionary containing the shortest known
        # distance from the start node to every node.
        # 
        # Initially, every node is set to infinity because 
        # we don't know how far away any node is yet.
        distances = {
            node: inf
            for node in self.graph
        }

        # Keep track of the previous node used to reach each node.
        # This will allow us to reconstruct the shortest path
        # after the algorithms finish.
        previous = {
            node: None
            for node in self.graph
        }

        # The distance from the starting node to itself is 0.
        distances[start] = 0

        # Use a min-heap as a priority queue.
        #
        # Each item contains:
        # (distance from start, node)
        #
        # The node with the smallest known distance will be
        # removed from the heap first.
        heap = [(0, start)]

        # Continue searching while there are nodes to process.
        while heap:

            # Get the node with the smallest known distance.
            current_distance, node = heappop(heap)

            # If we have already found a shorter path to this node,
            # skip this entry because it is an outdated value.
            if current_distance > distances[node]:
                continue

            # Once we reach the destination, we can stop.
            # Because Dijkstra processes nodes in order of distance,
            # this is the shortest possible distance to the end node.
            if node == end:
                break

            # Check every neighbor connected to the current node.
            #
            # neighbor = the connected node
            # weight = the distance between the two nodes
            for neighbor, weight in self.graph[node].items():

                # Calculate the distance to the neighbor by adding
                # the current distance to the edge's weight.
                new_distance = current_distance + weight

                # If this is a shorter path to the neighbor,
                # update the shortest distance.
                if new_distance < distances[neighbor]:

                    # Stor4e the new shortest distance.
                    distances[neighbor] = new_distance

                    # Remember that we reached this neighbor
                    # through the current node.
                    previous[neighbor] = node

                    # Add the updated distance and node to the heap
                    # so it can be processed later.
                    heappush(heap, (new_distance, neighbor))

        # If the destination still has an infinite distance,
        # there is nopath from start to end.
        if distances[end] == inf:
            return {}

        # Reconstruct the shortest path.
        # 
        # Start at the end node and follow the previous nodes
        # backwards until we reach the starting node.
        path = []
        current = end

        while current is not None:
            path.append(current)
            current = previous[current]

        # The path was constructed backwards, so reverse it
        # to get the path from start to end.
        path.reverse()

        # Return information about the shortest path.
        return {
            "path": path,

            # Store the cumulative distance from the start
            # for every node in the shortest path.
            "distances": {
                node: distances[node]
                for node in path
            },

            # The total shorteswt distance from start to end.
            "total_distance": distances[end]
        }