from heapq import heapify, heappop, heappush


class Graph:
    def __init__(self, graph: dict = {}):
        self.graph: dict = graph

    def add_edge(self, node1: str, node2: str, weight: float):
        if node1 not in self.graph:
            self.graph[node1] = {}
        self.graph[node1][node2] = weight

    def shortest_distances(self, source: str) -> dict[str, float]:
        distances = {node: float("inf") for node in self.graph}
        distances[source] = 0

        pq = [(0, source)]
        heapify(pq)

        visited = set()

        while pq:
            cur_dist, cur_node = heappop(pq)

            if cur_node in visited:
                continue

            visited.add(cur_node)

            for neighbour, weight in self.graph[cur_node].items():
                new_dist = cur_dist + weight
                if new_dist < distances[neighbour]:
                    distances[neighbour] = new_dist
                    heappush(pq, (new_dist, neighbour))

        return distances

    def shortest_path(self, source: str, target: str) -> list:
        predecessors = {node: None for node in self.graph}
        distances = self.shortest_distances(source)

        for node, distance in distances.items():
            for neighbour, weight in self.graph[node].items():
                if distances[neighbour] == distance + weight:
                    predecessors[neighbour] = node

        path = []
        current_node = target

        while current_node:
            path.append(current_node)
            current_node = predecessors[current_node]

        path.reverse()
        return path
