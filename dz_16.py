def bfs(graph, start):
    visited = [False] * len(graph)
    queue = [start]
    visited[start] = True
    head = 0
    while head < len(queue):
        node = queue[head]
        head += 1
        print("BFS відвідано:", node)
        for neighbor in graph[node]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)


def dfs(graph, start, visited=None):
    if visited is None:
        visited = [False] * len(graph)
    visited[start] = True
    print("DFS відвідано:", start)
    for neighbor in graph[start]:
        if not visited[neighbor]:
            dfs(graph, neighbor, visited)


def dijkstra(graph, start, target):
    inf = float("inf")
    dist = {v: inf for v in graph}
    prev = {v: None for v in graph}
    dist[start] = 0
    visited = set()
    while len(visited) < len(graph):
        u = None
        for v in graph:
            if v not in visited and (u is None or dist[v] < dist[u]):
                u = v
        if dist[u] == inf or u == target:
            break
        visited.add(u)
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
    if dist[target] == inf:
        return inf, []
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    return dist[target], path


graph = [
    [1, 2],
    [3, 4],
    [5],
    [],
    [5],
    []
]
start = 0

print("Для обхіду графу ушир:")
bfs(graph, start)
print()
print("Для пошуку углиб:")
dfs(graph, start)

weighted_graph = {
    0: [(1, 7), (2, 9), (5, 14)],
    1: [(0, 7), (2, 10), (3, 15)],
    2: [(0, 9), (1, 10), (3, 11), (5, 2)],
    3: [(1, 15), (2, 11), (4, 6)],
    4: [(3, 6), (5, 9)],
    5: [(0, 14), (2, 2), (4, 9)]
}

distance, path = dijkstra(weighted_graph, 0, 4)
print()
print("Оптимізація маршруту:")
print("Коротка відстань:", distance)
print("Маршрут:", " -> ".join(map(str, path)))