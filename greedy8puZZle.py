import heapq

goal = ((1,2,3),(4,5,6),(7,8,0))

def manhattan(state):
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
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                x, y = i, j

    moves = [(0,1),(0,-1),(1,0),(-1,0)]

    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = [list(row) for row in state]
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            neighbors.append(tuple(tuple(row) for row in new_state))

    return neighbors

def greedy_bfs(start):
    visited = set()
    pq = [] 
    heapq.heappush(pq, (manhattan(start), start, [start])) 

    # only difference between greedy bfs and a* is that in greedy bfs we are only using the heuristic function (manhattan) to determine the order of exploration, while in a* we are using both the actual cost from the start state to the current state (g) and the heuristic estimate of the cost to reach the goal (h) to calculate the total estimated cost (f = g + h) for each state. In greedy bfs, we prioritize states based solely on their heuristic value, which can lead to suboptimal paths and longer search times, while in a* we consider both the actual cost and the heuristic estimate to make more informed decisions about which states to explore next, often resulting in more efficient searches and optimal solutions.

    while pq:
        h, state, path = heapq.heappop(pq)

        if state == goal:
            for step in path:
                print(step)
            return

        if state in visited:
            continue

        visited.add(state)

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                heapq.heappush(pq, (manhattan(neighbor), neighbor, path + [neighbor]))

start = ((1,2,3),(4,0,6),(7,5,8))

greedy_bfs(start)