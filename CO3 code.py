from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['E', 'F'],
    'D': ['G'],
    'E': ['G', 'H'],
    'F': ['H', 'I'],
    'G': [],
    'H': [],
    'I': []
}

visited = set()
queue = deque()

source = 'A'
max_depth = 3

visited.add(source)
queue.append((source, 0))

reached = []

print("BFS Traversal:\n")

while queue:
    node, depth = queue.popleft()

    print(f"Visited: {node}, Depth: {depth}")

    if depth == max_depth:
        continue

    for neighbor in graph[node]:

        if neighbor not in visited:
            visited.add(neighbor)
            reached.append(neighbor)
            queue.append((neighbor, depth + 1))

print("\nUsers reached within depth 3:\n")
print(reached)