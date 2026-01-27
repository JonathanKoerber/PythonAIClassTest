from collections import deque

def breadth_first_search(graph, start):
    """
    Perform breadth-first search on a graph starting from a given node.
    
    Args:
        graph: Dictionary where keys are nodes and values are lists of adjacent nodes
        start: Starting node for the search
    
    Returns:
        List of nodes in BFS order
    """
    visited = set()
    queue = deque([start])
    result = []
    
    visited.add(start)
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return result


# Test case 1: Simple connected graph
def test_simple_graph():
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }
    result = breadth_first_search(graph, 'A')
    expected = ['A', 'B', 'C', 'D', 'E', 'F']
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Test 1 passed: {result}")


# Test case 2: Graph with isolated nodes
def test_disconnected_nodes():
    graph = {
        1: [2, 3],
        2: [1, 4],
        3: [1],
        4: [2],
        5: [6],
        6: [5]
    }
    result = breadth_first_search(graph, 1)
    expected = [1, 2, 3, 4]
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Test 2 passed: {result}")


if __name__ == "__main__":
    test_simple_graph()
    test_disconnected_nodes()
    print("All tests passed!")