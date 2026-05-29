# Water Jug Problem using BFS

from collections import deque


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


# BFS function
def bfs():

    visited = set() # Track visited states

    queue = deque() # Queue for BFS

    # Start state and path
    queue.append(((0, 0), [(0, 0)])) # ((x, y), path) where path is the sequence of states leading to (x, y)

    while queue: # Loop until queue is empty 

        # Remove first element
        (x, y), path = queue.popleft()

        # Skip visited states
        if (x, y) in visited:
            continue

        visited.add((x, y))

        # Goal condition
        if x == 2:
            return path

        # Generate next states
        for nx, ny in get_next_states(x, y):

            if (nx, ny) not in visited:

                new_path = path + [(nx, ny)]

                queue.append(((nx, ny), new_path))

    return None


# Main
result = bfs()

if result:

    print("Solution Path:")

    for state in result:
        print(state)

else:
    print("No solution found")