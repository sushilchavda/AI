from collections import deque

# Jug capacities and target amount
CAP_X, CAP_Y = 4, 3
GOAL = 2

# Generate all possible next states
def get_successors(state):
    x, y = state
    successors = []

    # Fill or empty either jug
    successors.append((CAP_X, y))
    successors.append((x, CAP_Y))
    successors.append((0, y))
    successors.append((x, 0))

    # Pour Jug X into Jug Y
    pour = min(x, CAP_Y - y)
    successors.append((x - pour, y + pour))

    # Pour Jug Y into Jug X
    pour2 = min(y, CAP_X - x)
    successors.append((x + pour2, y - pour2))

    return successors

# Breadth First Search function
def bfs(start):
    queue = deque([(start, [])])
    visited = set([start])

    while queue:
        state, path = queue.popleft()

        # Check whether the goal amount is reached
        if state[0] == GOAL or state[1] == GOAL:
            return path + [state]

        # Generate and explore unvisited states level by level
        for new_state in get_successors(state):
            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [state]))

    return None

# Initial state: both jugs are empty
start = (0, 0)

# Find the solution
solution = bfs(start)

if solution:
    print("Solution found in", len(solution) - 1, "moves:\n")
    for step in solution:
        print(f"Jug X: {step[0]}L  Jug Y: {step[1]}L")
else:
    print("No solution found")
