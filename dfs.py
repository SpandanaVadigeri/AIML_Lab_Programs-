# Water Jug Problem using DFS

# Generate next states based on given rules
def get_next_states(x, y):
    states = []

    # Rule 1: Fill Jug-A (4L)
    states.append((4, y))

    # Rule 2: Fill Jug-B (3L)
    states.append((x, 3))

    # Rule 3: Empty Jug-A
    states.append((0, y))

    # Rule 4: Empty Jug-B
    states.append((x, 0))

    # Rule 5: Pour A -> B
    d = min(x, 3 - y)
    states.append((x - d, y + d))

    # Rule 6: Pour B -> A
    d = min(y, 4 - x)
    states.append((x + d, y - d))

    return states


# DFS function
def dfs(x, y, visited, path):
    if (x, y) in visited:
        return False

    visited.add((x, y))
    path.append((x, y))

    # Goal condition: (2, y)
    if x == 2:
        return True

    # Explore next states
    for nx, ny in get_next_states(x, y):
        if dfs(nx, ny, visited, path):
            return True

    path.pop() # backtrack
    return False


# Main
visited = set()
path = []

if dfs(0, 0, visited, path):
    print("Solution Path:")
    for state in path:
        print(state)
else:
    print("No solution found")