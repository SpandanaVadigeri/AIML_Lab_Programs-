import heapq

goal = ((1,2,3),(4,5,6),(7,8,0))

def manhattan(state): # We are calculating the Manhattan distance heuristic for a given state of the 8-puzzle game. The Manhattan distance is the sum of the absolute differences of the current positions of the tiles from their goal positions. In this function, we iterate through each tile in the 3x3 grid (represented as a tuple of tuples) and calculate the distance for each tile that is not in its correct position (i.e., not equal to 0). We determine the current position (i, j) of each tile and its goal position (x, y) based on its value, and then we add the absolute differences of their row and column indices to get the total Manhattan distance for the state. This heuristic helps us estimate how far we are from reaching the goal state in the A* search algorithm.
    dist = 0
    for i in range(3):
        for j in range(3):
            val = state[i][j]
            if val != 0:
                x = (val - 1) // 3
                y = (val - 1) % 3
                dist += abs(i - x) + abs(j - y)
    return dist

def get_neighbors(state):
    neighbors = []
    for i in range(3): # We are iterating through each cell in the 3x3 grid of the 8-puzzle state to find the position of the empty tile (represented by 0). The outer loop iterates over the rows (i) and the inner loop iterates over the columns (j). When we find the cell that contains 0, we store its coordinates (x, y) for later use in generating neighboring states by sliding adjacent tiles into the empty space. This is a crucial step in the A* search algorithm as it allows us to explore all possible moves from the current state.
        for j in range(3):
            if state[i][j] == 0:
                x, y = i, j

    moves = [(0,1),(0,-1),(1,0),(-1,0)]

    for dx, dy in moves:
        nx, ny = x + dx, y + dy # We are generating the coordinates of the neighboring state by applying the possible moves (right, left, down, up) to the current position of the empty tile (x, y). The variables dx and dy represent the change in row and column indices for each move. By adding dx to x and dy to y, we calculate the new coordinates (nx, ny) for the neighboring state. We will later check if these new coordinates are within the bounds of the grid and if so, we will create a new state by swapping the empty tile with the adjacent tile at (nx, ny) to generate a valid neighboring state for exploration in the A* search algorithm.
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = [list(row) for row in state] # We are creating a new state by converting the current state (which is a tuple of tuples) into a list of lists. This is necessary because tuples are immutable in Python, and we need to be able to modify the state by swapping tiles to generate neighboring states. By using a list comprehension, we create a new list of lists where each row of the original state is converted from a tuple to a list, allowing us to perform the necessary modifications to create new states for the A* search algorithm.
           # also can be written as : new_state = [list(state[0]), list(state[1]), list(state[2])]
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            neighbors.append(tuple(tuple(row) for row in new_state))
            # neighbors.append(tuple(tuple(row) for row in new_state)) this as well can be written as : neighbors.append((tuple(new_state[0]), tuple(new_state[1]), tuple(new_state[2]))) because we need to convert the new state back to a tuple of tuples before appending it to the neighbors list, as the states in our A* search algorithm are represented as tuples of tuples for immutability and consistency with the goal state representation.


    return neighbors

def a_star(start):
    visited = set() # We are initializing an empty set called visited to keep track of the states that have already been explored during the A* search algorithm. This is important to avoid revisiting the same state multiple times, which can lead to infinite loops and inefficient search. By adding each explored state to the visited set, we can quickly check if a state has already been processed before adding it to the priority queue for further exploration, ensuring that we only explore unique states in our search for the solution to the 8-puzzle problem.
    pq = [] # We are initializing an empty list called pq to be used as a priority queue for the A* search algorithm. In Python, we can use the heapq module to implement a priority queue using a list. The priority queue will store tuples of the form (f, g, state, path), where f is the total estimated cost (g + h) to reach the goal from the start state through the current state, g is the actual cost from the start state to the current state, state is the current configuration of the 8-puzzle board, and path is the sequence of states leading to the current state. By using a priority queue, we can efficiently retrieve the next state with the lowest estimated cost to explore in our search for the solution.
    heapq.heappush(pq, (manhattan(start), 0, start, [start]))
    # We are pushing the initial state of the 8-puzzle board onto the priority queue (pq) as a tuple containing the estimated total cost (f), the actual cost from the start state to the current state (g), the current state itself, and the path taken to reach that state. The estimated total cost is calculated using the manhattan function, which provides a heuristic estimate of how far we are from the goal state. The actual cost (g) is initialized to 0 since we are starting at the initial state. The path is initialized with the start state as the first element, and it will be updated as we explore neighboring states during the A* search algorithm.

    while pq:
        f, g, state, path = heapq.heappop(pq) 
        # We are popping the state with the lowest estimated total cost (f) from the priority queue (pq) to explore next in the A* search algorithm. The heapq.heappop function retrieves and removes the smallest element from the priority queue, which is the state with the lowest f value. This allows us to prioritize exploring states that are estimated to be closer to the goal state, improving the efficiency of our search for a solution to the 8-puzzle problem. The variables f, g, state, and path are unpacked from the tuple returned by heappop for further processing in the search algorithm.

        if state == goal:
            for step in path:
                print(step)
            return

        if state in visited:
            continue

        visited.add(state)

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                g_new = g + 1
                f_new = g_new + manhattan(neighbor)
                heapq.heappush(pq, (f_new, g_new, neighbor, path + [neighbor]))

start = ((1,2,3),(4,0,6),(7,5,8))

a_star(start)