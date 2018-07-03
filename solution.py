def depth_first(graph, start):
    """Visit the reachable vertices of an adjacency-list graph in depth-first order."""
    pending = list([start])
    seen = set()
    order = []
    while pending:
        node = pending.pop()
        if node in seen:
            continue
        seen.add(node)
        order.append(node)
        for neighbor in reversed(graph[node]):
            if neighbor not in seen:
                pending.append(neighbor)
    return order
