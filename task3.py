import heapq
from typing import Dict, List, Tuple, Union


Graph = Dict[str, List[Tuple[str, int]]]
Distances = Dict[str, Union[float, int]]

def dijkstra(graph: Graph, start_vertex: str) -> Distances:
    distances = {vertex: float('inf') for vertex in graph}
    distances[start_vertex] = 0

    priority_queue = [(0, start_vertex)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex]:
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances

if __name__ == "__main__":
    graph: Graph = {
        'A': [('B', 10), ('C', 3)],
        'B': [('C', 1), ('D', 2)],
        'C': [('A', 3), ('B', 4), ('D', 8), ('E', 2)],
        'D': [('B', 2), ('E', 7)],
        'E': [('C', 2), ('D', 9)]
    }

    start_node = 'A'
    shortest_paths = dijkstra(graph, start_node)

    print(f"Найкоротші шляхи від вершини '{start_node}':")
    for vertex, distance in shortest_paths.items():
        if distance == float('inf'):
            print(f"  До вершини {vertex}: шлях не існує")
        else:
            print(f"  До вершини {vertex}: {distance}")
