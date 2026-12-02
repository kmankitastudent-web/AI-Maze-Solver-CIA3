# AI Maze Solver – Intelligent Pathfinding Agent

**CIA-3 | BTAM531 – Artificial Intelligence**

## Project overview
AI Maze Solver is a software-based intelligent agent developed in Python. It autonomously finds a shortest route from a start cell to a goal cell in a grid maze while avoiding obstacles.

## AI technique
The project uses **A* (A-Star) Search**:
- `g(n)`: actual cost from the start to the current cell.
- `h(n)`: estimated remaining cost, calculated using Manhattan distance.
- `f(n) = g(n) + h(n)`: estimated total path cost.
- A priority queue selects the next cell with the smallest `f(n)`.

Each move has a cost of 1, and movement is allowed up, down, left and right. With this heuristic and movement model, A* finds a shortest path when one exists.

## Requirements
- Python 3
- Tkinter (usually included with standard Python installations)

No external packages or API keys are required.

## Run the project
1. Extract this folder.
2. Open the folder in Visual Studio Code.
3. Open the terminal in that folder.
4. Run:

```bash
python main.py
```

If `python` does not work on Windows, try:

```bash
py main.py
```

## How to use
1. Click **Generate Maze** to create random obstacles, or click cells to add/remove walls yourself.
2. Click **Solve with AI**.
3. Watch the agent explore cells and animate the final route.
4. **Clear Walls** removes obstacles; **Reset** resets the board.

Legend:
- Green: Start
- Red: Goal
- Dark: Wall
- Blue: Explored cells
- Yellow: Final path

## Project files
- `main.py` – complete Python application and A* agent.
- `Project_Report.docx` – editable project report.
- `Project_Report.md` – report in Markdown.
- `requirements.txt` – dependency note.
- `SCREENSHOTS_README.txt` – instructions for capturing evidence.

## Limitations and future scope
The current version uses a fixed grid, four-direction movement and equal movement costs. Future improvements can include diagonal movement, weighted terrain, user-defined start/goal positions, maze generation algorithms, and comparison of A* with BFS and Dijkstra's algorithm.
