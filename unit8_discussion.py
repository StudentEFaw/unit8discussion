"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Safely handle a missing starting node or empty graph.
    if start not in graph:
        return []

    visited = {start}
    queue = deque([start])
    order = []

    # A queue uses FIFO, allowing BFS to visit nodes level by level.
    while queue:
        current = queue.popleft()
        order.append(current)

        # Neighbors are added to the queue so they can be visited
        # before moving deeper into the graph.
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # Unlike DFS, BFS explores nearby nodes before deeper connections.
    return order



def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.
    # Nodes represent movies on a streaming platform.
    # Edges represent similarities between movies.

    graph = {
        "Movie A": ["Movie B", "Movie C"],
        "Movie B": ["Movie A", "Movie D", "Movie E"],
        "Movie C": ["Movie A", "Movie F"],
        "Movie D": ["Movie B"],
        "Movie E": ["Movie B", "Movie F"],
        "Movie F": ["Movie C", "Movie E"]
    }

    print("\n=== GRAPH STRUCTURE ===")
    for node, neighbors in graph.items():
        print(f"{node}: {neighbors}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    start = "Movie A"

    # BFS visits the starting movie, its immediate connections,
    # and then movies that are connected at deeper levels.
    print("Starting node:", start)
    print("Original traversal:", bfs(graph, start))

    # Add a new movie and connect it to Movie C.
    graph["Movie G"] = ["Movie C"]
    graph["Movie C"].append("Movie G")

    print("\nAdded Movie G and connected it to Movie C.")
    print("Updated traversal:", bfs(graph, start))

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    # Edge Case 1: Starting from a different node changes the order.
    print("Different starting node:", bfs(graph, "Movie D"))

    # Edge Case 2: A missing starting node returns an empty list.
    print("Missing starting node:", bfs(graph, "Movie Z"))

    # Edge Case 3: A disconnected node cannot be reached from Movie A.
    graph["Movie H"] = []
    print("Disconnected graph:", bfs(graph, "Movie A"))

    # Edge Case 4: An empty graph returns an empty list.
    print("Empty graph:", bfs({}, "Movie A"))

    # Edge Case 5: A single-node graph only visits that node.
    print("Single-node graph:", bfs({"Movie A": []}, "Movie A"))



if __name__ == "__main__":
    main()