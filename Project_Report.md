# AI Maze Solver – Design and Development of an Intelligent Pathfinding Agent

**Course:** BTAM531 – Artificial Intelligence  
**Assessment:** CIA-3  
**Student Name:** K. Ankita  
**Project Type:** Python software-based AI agent

## 1. Abstract
AI Maze Solver is a Python-based intelligent agent that solves a maze by finding a shortest route from a starting cell to a destination while avoiding blocked cells. The application provides an interactive grid where users can create obstacles or generate a random maze. The agent applies the A* search algorithm, evaluates possible movements and displays the explored cells and final route. The project demonstrates an AI agent's perception of a problem state, decision-making, goal-directed search and problem-solving.

## 2. Problem Statement
Finding a valid and efficient route through a space containing obstacles is a common pathfinding problem. Manually identifying a route can be difficult when the maze is large or contains many blocked cells. The objective is to develop a software-based intelligent agent that automatically searches for a shortest route from a defined start position to a goal position.

## 3. Objectives
- Develop an interactive maze application using Python.
- Implement an intelligent agent using A* search.
- Avoid obstacles while exploring the grid.
- Find a shortest path when a route exists.
- Visually display the agent's exploration and final solution.
- Show basic performance information such as explored nodes and path length.

## 4. Tools and Technologies
- Programming language: Python 3
- GUI: Tkinter
- Search/data structure: A* search and priority queue (`heapq`)
- Heuristic: Manhattan distance
- Development environment: Visual Studio Code

## 5. Intelligent Agent Design
The agent receives the maze grid as its environment. It has a start state, a goal state, available neighbouring cells and blocked cells. Its goal is to reach the destination while minimizing the number of moves.

**Agent components:**
1. Environment: the grid containing open cells and walls.
2. Initial state: top-left cell `(0, 0)`.
3. Goal state: bottom-right cell `(14, 19)`.
4. Actions: move up, down, left or right.
5. State transition: move to a valid adjacent cell that is not a wall.
6. Goal test: check whether the current cell is the goal.
7. Path cost: one unit per move.

## 6. AI Algorithm – A* Search
A* is an informed search algorithm. It combines the cost already incurred and an estimate of the remaining cost.

`f(n) = g(n) + h(n)`

- `g(n)` is the actual cost from the start to node `n`.
- `h(n)` is the estimated cost from node `n` to the goal.
- `f(n)` is the estimated total cost of a solution through node `n`.

The project uses Manhattan distance:

`h(n) = |row(n) - row(goal)| + |column(n) - column(goal)|`

A priority queue selects the node with the lowest estimated total cost. The algorithm records parent cells so that the final route can be reconstructed after reaching the goal.

## 7. Working Procedure
1. The application displays a grid with a start and goal.
2. The user creates walls manually or generates a random maze.
3. The user starts the AI search.
4. A* evaluates reachable neighbouring cells and prioritizes them using `f(n)`.
5. The agent stops when it reaches the goal or when no route remains.
6. The application animates explored cells and the final path.
7. The application displays the number of explored nodes and path length.

## 8. Results and Screenshots
Insert screenshots captured from the running application:
- Screenshot 1: Initial application/grid.
- Screenshot 2: Maze containing obstacles.
- Screenshot 3: AI exploration in progress.
- Screenshot 4: Final path and success message.
- Screenshot 5 (optional): A maze with no available route.

**Result:** When a valid route exists, the agent identifies and displays a shortest path under the project's four-direction, equal-cost movement model. If no route exists, it reports that no path was found.

## 9. Applications
A* pathfinding is relevant to route planning, robot navigation, game character movement, warehouse navigation and map-based navigation systems. This project is a simplified grid-world demonstration of the same general problem-solving approach.

## 10. Limitations
- The maze is represented as a fixed-size grid.
- Movement is limited to four directions.
- Every move has the same cost.
- The application does not use live maps or real-world GPS data.

## 11. Future Enhancements
- Add diagonal movement and weighted terrain.
- Allow users to move the start and goal positions.
- Compare A* with Breadth-First Search and Dijkstra's algorithm.
- Add multiple levels and difficulty settings.
- Display execution time and additional search statistics.

## 12. Conclusion
The AI Maze Solver demonstrates a goal-directed intelligent agent using the A* search algorithm. It observes the maze, evaluates possible actions, avoids obstacles and selects a shortest route to the goal. The interactive Python application makes the agent's decision-making process visible and provides a practical demonstration of AI search and problem-solving.

## 13. References
1. Stuart Russell and Peter Norvig, *Artificial Intelligence: A Modern Approach*, sections on informed search.
2. Python documentation – Tkinter: https://docs.python.org/3/library/tkinter.html
3. Python documentation – heapq: https://docs.python.org/3/library/heapq.html
