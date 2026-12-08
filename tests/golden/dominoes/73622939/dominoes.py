def can_chain(dominoes):
    if not dominoes:
        return []

    graph = {}

    # Build the graph
    for index, (a, b) in enumerate(dominoes):
        graph.setdefault(a, []).append((b, index))
        graph.setdefault(b, []).append((a, index))

    # Every vertex must have an even degree
    for vertex in graph:
        if len(graph[vertex]) % 2 != 0:
            return None

    # Check graph connectivity
    visited = set()

    def dfs(vertex):
        visited.add(vertex)

        for neighbor, _ in graph[vertex]:
            if neighbor not in visited:
                dfs(neighbor)

    start = dominoes[0][0]
    dfs(start)

    if len(visited) != len(graph):
        return None

    # Find Eulerian circuit using Hierholzer's algorithm
    used = set()
    stack = [start]
    path = []

    while stack:
        vertex = stack[-1]

        # Skip already used dominoes
        while graph[vertex] and graph[vertex][-1][1] in used:
            graph[vertex].pop()

        if graph[vertex]:
            neighbor, index = graph[vertex].pop()

            if index not in used:
                used.add(index)
                stack.append(neighbor)
        else:
            path.append(stack.pop())

    # Verify all dominoes were used
    if len(used) != len(dominoes):
        return None

    # Reverse the Eulerian path
    path.reverse()

    # Convert vertices into dominoes
    result = []

    for i in range(len(path) - 1):
        result.append((path[i], path[i + 1]))

    # Ensure the chain is circular
    if result and result[0][0] != result[-1][1]:
        return None

    return result