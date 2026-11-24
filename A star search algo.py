
import heapq

def A_STAR(graph, heuristic, start, goal):

    if start not in graph:
        print("Invalid start node")
        return

    if goal not in graph:
        print("Goal node does not exist")
        return

    OPEN = [(heuristic[start], start)]
    g = {start: 0}
    parent = {start: None}

    while OPEN:
        f, current = heapq.heappop(OPEN)

        if f != g[current] + heuristic[current]:
            continue

        if current == goal:
            path = []
            node = goal

            while node is not None:
                path.append(node)
                node = parent[node]

            path.reverse()
            print("Shortest Path:", " -> ".join(path))
            print("Total Cost:", g[goal])
            return

        for neighbour, cost in graph[current].items():
            new_g = g[current] + cost

            if neighbour not in g or new_g < g[neighbour]:
                g[neighbour] = new_g
                parent[neighbour] = current
                new_f = new_g + heuristic[neighbour]
                heapq.heappush(OPEN, (new_f, neighbour))

    print("No path exists")


# Base Graph
graph = {
    'A': {'B': 1, 'C': 2, 'H': 7},
    'B': {'D': 4, 'E': 6},
    'C': {'F': 3, 'G': 2},
    'D': {'E': 7},
    'E': {},
    'F': {'H': 1},
    'G': {'H': 2},
    'H': {}
}

heuristic = {
    'A': 5, 'B': 3, 'C': 4, 'D': 2,
    'E': 6, 'F': 3, 'G': 1, 'H': 0
}

# Test Case 1 to 5
test_cases = [
    ('A', 'H'),
    ('A', 'A'),
    ('A', 'D'),
    ('A', 'F'),
    ('A', 'Z')
]

for i, (start, goal) in enumerate(test_cases, 1):
    print("\nTest Case", i)
    A_STAR(graph, heuristic, start, goal)


# Test Case 6 - Disconnected Node
graph6 = {
    'A': {'B': 2},
    'B': {'A': 2},
    'C': {}
}

heuristic6 = {
    'A': 2,
    'B': 1,
    'C': 0
}

print("\nTest Case 6")
A_STAR(graph6, heuristic6, 'A', 'C')


# Test Case 7 - Direct vs Alternative Path
print("\nTest Case 7")
A_STAR(graph, heuristic, 'A', 'H')


# Test Case 8 - Invalid Start Node
print("\nTest Case 8")
A_STAR(graph, heuristic, 'X', 'H')
