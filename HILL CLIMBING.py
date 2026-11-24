
def HILL_CLIMBING(graph, values, initial_state):

    if initial_state not in graph:
        print("Invalid initial state")
        return

    current = initial_state

    while graph[current]:
        best_neighbour = current

        for neighbour in graph[current]:
            if values[neighbour] > values[best_neighbour]:
                best_neighbour = neighbour

        if best_neighbour == current:
            break

        current = best_neighbour

    print("Final State:", current)
    print("Evaluation Value:", values[current])


# Enter Multiple Test Cases

test_cases = [
    (
        {
            'A': ['B', 'C'],
            'B': ['D', 'E'],
            'C': ['F', 'G'],
            'D': [], 'E': [], 'F': [], 'G': []
        },
        {'A': 2, 'B': 4, 'C': 5,
         'D': 7, 'E': 6, 'F': 8, 'G': 9},
        'A'
    ),

    (
        {
            'A': ['B', 'C'],
            'B': [], 'C': []
        },
        {'A': 10, 'B': 5, 'C': 7},
        'A'
    ),

    (
        {
            'A': ['B'],
            'B': []
        },
        {'A': 3, 'B': 8},
        'A'
    ),

    (
        {
            'A': ['B', 'C'],
            'B': ['D'],
            'C': ['E'],
            'D': [], 'E': []
        },
        {'A': 3, 'B': 8, 'C': 5, 'D': 6, 'E': 10},
        'A'
    ),

    (
        {
            'A': ['B', 'C'],
            'B': [], 'C': []
        },
        {'A': 5, 'B': 5, 'C': 5},
        'A'
    ),

    (
        {
            'A': ['B', 'C'],
            'B': [], 'C': []
        },
        {'A': 9, 'B': 6, 'C': 4},
        'A'
    ),

    (
        {
            'A': ['B', 'C', 'D'],
            'B': [], 'C': [], 'D': []
        },
        {'A': 2, 'B': 5, 'C': 9, 'D': 7},
        'A'
    ),

    (
        {'A': []},
        {'A': 5},
        'A'
    ),

    (
        {
            'A': ['B'],
            'B': []
        },
        {'A': 3, 'B': 8},
        'X'
    ),

    (
        {
            'A': ['B', 'C'],
            'B': ['D'],
            'C': ['E'],
            'D': [], 'E': []
        },
        {'A': 2, 'B': 8, 'C': 4, 'D': 6, 'E': 10},
        'A'
    )
]


# Execute All Test Cases
for i, (graph, values, initial_state) in enumerate(test_cases, 1):

    print("\nTest Case", i)
    HILL_CLIMBING(graph, values, initial_state)
