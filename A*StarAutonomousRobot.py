import heapq

# For each cell, the goal is to calculate: 
# f(n) = g(n) + h(n)
# With: 
# g(n) = cost since the beginning
# f(n) = final cost
# h(n) = local cell cost


# heuristic = estimation of the remaining cost to attain the objective. 

def heuristic(a, b):
  return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(grid, start, goal):
  open_set = []
  heapq.heappush(open_set, (0, start))
  came_from = {}
  g_score = {start : 0}
  directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
  while open_set:
    score, current = heapq.heappop(open_set)

    if current == goal: 
      path = []
      while current in came_from:
        path.append(current)
        current = came_from[current]
      path.append(start)
      return path[::-1]
    
    for dx, dy in directions:
      neighbor = (current[0] + dx, current[1] + dy)
      if (0 <= neighbor[0] <len(grid[0]) and 0 <= neighbor[1] <= len(grid) and grid[neighbor[0]][neighbor[1]] == 0):
        tentative_g = g_score[current] + 1
        if neighbor not in g_score or tentative_g < g_score[neighbor]:
          came_from[neighbor] = current 
          g_score[neighbor] = tentative_g
          score = tentative_g + heuristic(neighbor, goal)
          heapq.push(open_set, (score, neighbor))

  return None

path = astar(grid, start, goal)

for position in path: 
  print("Le robot se déplace vers", position)
