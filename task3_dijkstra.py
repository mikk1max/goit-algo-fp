import heapq


def dijkstra(graph, start):
    distances = {v: float("inf") for v in graph}
    distances[start] = 0
    heap = [(0, start)]
    while heap:
        current_dist, u = heapq.heappop(heap)
        for v, w in graph[u].items():
            if current_dist + w < distances[v]:
                distances[v] = current_dist + w
                heapq.heappush(heap, (distances[v], v))
    return distances


def run_dijkstra():
    graph = {
        "A": {"B": 1, "C": 4},
        "B": {"A": 1, "C": 2, "D": 5},
        "C": {"A": 4, "B": 2, "D": 1},
        "D": {"B": 5, "C": 1},
    }
    start = "A"
    distances = dijkstra(graph, start)
    print("Найкоротші відстані від вершини", start)
    for node, dist in distances.items():
        print(f"{node}: {dist}")
