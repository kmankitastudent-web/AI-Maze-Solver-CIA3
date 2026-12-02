"""
AI Maze Solver - Intelligent Pathfinding Agent
CIA-3 | BTAM531 - Artificial Intelligence

Run: python main.py
Uses only Python standard-library modules (Tkinter, heapq, random).
"""

import tkinter as tk
from tkinter import messagebox
import heapq
import random

ROWS = 15
COLS = 20
CELL = 32
START = (0, 0)
GOAL = (ROWS - 1, COLS - 1)

BG = "#101827"
PANEL = "#182438"
EMPTY = "#f4f6fa"
WALL = "#273449"
START_COLOR = "#22a06b"
GOAL_COLOR = "#e05252"
VISITED = "#a8c9f5"
PATH = "#ffd166"
GRID = "#cbd5e1"


class AIMazeSolver:
    """A* search agent that finds a shortest path through a grid maze."""

    def __init__(self, root):
        self.root = root
        self.root.title("AI Maze Solver | Intelligent Pathfinding Agent")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        self.walls = set()
        self.visited = set()
        self.path = []
        self.animating = False
        self.solution_found = False

        self.status_var = tk.StringVar(value="Create a maze, then click 'Solve with AI'.")
        self.stats_var = tk.StringVar(value="Nodes explored: 0     Path length: 0")

        self.build_interface()
        self.draw_grid()

    def build_interface(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=18, pady=(16, 8))

        tk.Label(
            header, text="AI MAZE SOLVER", font=("Segoe UI", 20, "bold"),
            fg="#f8fafc", bg=BG
        ).pack(anchor="w")
        tk.Label(
            header, text="Intelligent Pathfinding Agent using A* Search",
            font=("Segoe UI", 10), fg="#a9b8cc", bg=BG
        ).pack(anchor="w", pady=(2, 0))

        body = tk.Frame(self.root, bg=BG)
        body.pack(padx=18, pady=8)

        self.canvas = tk.Canvas(
            body, width=COLS * CELL, height=ROWS * CELL,
            bg=EMPTY, highlightthickness=0
        )
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.on_grid_click)

        controls = tk.Frame(self.root, bg=PANEL, padx=12, pady=12)
        controls.pack(fill="x", padx=18, pady=(8, 6))

        buttons = [
            ("Generate Maze", self.generate_maze, "#2864dc"),
            ("Solve with AI", self.solve, "#16865b"),
            ("Clear Walls", self.clear_walls, "#526176"),
            ("Reset", self.reset, "#9a5b28"),
        ]
        for label, command, color in buttons:
            tk.Button(
                controls, text=label, command=command,
                font=("Segoe UI", 9, "bold"), fg="white", bg=color,
                activebackground=color, activeforeground="white",
                relief="flat", padx=10, pady=9, cursor="hand2"
            ).pack(side="left", padx=4)

        tk.Label(
            self.root, text="Tip: Click empty cells to add/remove walls. Start = green | Goal = red",
            font=("Segoe UI", 9), fg="#c2ccda", bg=BG
        ).pack(pady=(5, 2))

        tk.Label(
            self.root, textvariable=self.status_var,
            font=("Segoe UI", 10, "bold"), fg="#f8fafc", bg=BG
        ).pack(pady=(7, 2))

        tk.Label(
            self.root, textvariable=self.stats_var,
            font=("Segoe UI", 9), fg="#a9b8cc", bg=BG
        ).pack(pady=(0, 14))

    def draw_grid(self):
        self.canvas.delete("all")
        for r in range(ROWS):
            for c in range(COLS):
                cell = (r, c)
                x1, y1 = c * CELL, r * CELL
                x2, y2 = x1 + CELL, y1 + CELL

                color = EMPTY
                if cell in self.walls:
                    color = WALL
                if cell in self.visited:
                    color = VISITED
                if cell in self.path:
                    color = PATH
                if cell == START:
                    color = START_COLOR
                if cell == GOAL:
                    color = GOAL_COLOR

                self.canvas.create_rectangle(
                    x1, y1, x2, y2, fill=color, outline=GRID, width=1
                )

                if cell == START:
                    self.canvas.create_text(
                        (x1 + x2) / 2, (y1 + y2) / 2,
                        text="S", fill="white", font=("Segoe UI", 10, "bold")
                    )
                elif cell == GOAL:
                    self.canvas.create_text(
                        (x1 + x2) / 2, (y1 + y2) / 2,
                        text="G", fill="white", font=("Segoe UI", 10, "bold")
                    )

    def on_grid_click(self, event):
        if self.animating:
            return
        c = event.x // CELL
        r = event.y // CELL
        cell = (r, c)
        if not (0 <= r < ROWS and 0 <= c < COLS):
            return
        if cell in (START, GOAL):
            return
        if cell in self.walls:
            self.walls.remove(cell)
        else:
            self.walls.add(cell)
        self.clear_solution(redraw=False)
        self.status_var.set("Maze edited. Click 'Solve with AI' when ready.")
        self.draw_grid()

    def clear_solution(self, redraw=True):
        self.visited = set()
        self.path = []
        self.solution_found = False
        self.stats_var.set("Nodes explored: 0     Path length: 0")
        if redraw:
            self.draw_grid()

    def generate_maze(self):
        if self.animating:
            return
        self.walls.clear()
        # Random obstacles; keep a guaranteed open corridor along top and right edges.
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) not in (START, GOAL) and r != 0 and c != COLS - 1:
                    if random.random() < 0.27:
                        self.walls.add((r, c))
        self.clear_solution(redraw=False)
        self.status_var.set("Random maze generated. The AI is ready to search.")
        self.draw_grid()

    def clear_walls(self):
        if self.animating:
            return
        self.walls.clear()
        self.clear_solution(redraw=False)
        self.status_var.set("All walls cleared.")
        self.draw_grid()

    def reset(self):
        if self.animating:
            return
        self.walls.clear()
        self.clear_solution(redraw=False)
        self.status_var.set("Board reset. Create your own maze or generate one.")
        self.draw_grid()

    @staticmethod
    def heuristic(a, b):
        """Manhattan distance: estimated cost from a cell to the goal."""
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def get_neighbors(self, node):
        r, c = node
        candidates = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
        return [
            (nr, nc) for nr, nc in candidates
            if 0 <= nr < ROWS and 0 <= nc < COLS
            and (nr, nc) not in self.walls
        ]

    def a_star_search(self):
        """Return explored order and reconstructed shortest path (or empty path)."""
        open_heap = []
        counter = 0
        heapq.heappush(open_heap, (self.heuristic(START, GOAL), counter, START))

        came_from = {}
        g_score = {START: 0}
        closed = set()
        explored_order = []

        while open_heap:
            _, _, current = heapq.heappop(open_heap)

            if current in closed:
                continue
            closed.add(current)
            explored_order.append(current)

            if current == GOAL:
                path = [GOAL]
                while path[-1] != START:
                    path.append(came_from[path[-1]])
                path.reverse()
                return explored_order, path

            for neighbor in self.get_neighbors(current):
                tentative_g = g_score[current] + 1
                if tentative_g < g_score.get(neighbor, float("inf")):
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score = tentative_g + self.heuristic(neighbor, GOAL)
                    counter += 1
                    heapq.heappush(open_heap, (f_score, counter, neighbor))

        return explored_order, []

    def solve(self):
        if self.animating:
            return
        self.clear_solution(redraw=False)
        explored, path = self.a_star_search()
        self.status_var.set("AI is exploring the maze...")
        self.stats_var.set(f"Nodes explored: {len(explored)}     Path length: {max(0, len(path) - 1)}")
        self.animating = True
        self.animate_exploration(explored, path, 0)

    def animate_exploration(self, explored, path, index):
        if index < len(explored):
            cell = explored[index]
            if cell not in (START, GOAL):
                self.visited.add(cell)
            self.draw_grid()
            self.root.after(12, lambda: self.animate_exploration(explored, path, index + 1))
        else:
            if path:
                self.animate_path(path, 0)
            else:
                self.animating = False
                self.status_var.set("No path found. Change the walls and try again.")

    def animate_path(self, path, index):
        if index < len(path):
            self.path.append(path[index])
            self.draw_grid()
            self.root.after(35, lambda: self.animate_path(path, index + 1))
        else:
            self.animating = False
            self.solution_found = True
            self.status_var.set("Success! The AI agent reached the destination.")
            self.stats_var.set(
                f"Nodes explored: {len(self.visited) + 2}     Path length: {len(path) - 1} steps"
            )


def main():
    root = tk.Tk()
    app = AIMazeSolver(root)
    root.mainloop()


if __name__ == "__main__":
    main()
