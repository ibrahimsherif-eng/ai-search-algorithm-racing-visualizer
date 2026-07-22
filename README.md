<div align="center">

<img src="Photos/project_interface.png" alt="AI Search Algorithm Racing Visualizer main interface" width="800"/>

# 🏁 AI Search Algorithm Racing Visualizer

### An interactive desktop platform for visualizing, comparing, and racing classical AI search algorithms across multiple problem domains in real time

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![PyQt5](https://img.shields.io/badge/GUI-PyQt5-41CD52?style=flat-square&logo=qt&logoColor=white)](https://pypi.org/project/PyQt5/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/ibrahimsherif-eng/ai-search-algorithm-racing-visualizer?style=flat-square)](https://github.com/ibrahimsherif-eng/ai-search-algorithm-racing-visualizer/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/ibrahimsherif-eng/ai-search-algorithm-racing-visualizer?style=flat-square)](https://github.com/ibrahimsherif-eng/ai-search-algorithm-racing-visualizer/network/members)
[![GitHub Issues](https://img.shields.io/github/issues/ibrahimsherif-eng/ai-search-algorithm-racing-visualizer?style=flat-square)](https://github.com/ibrahimsherif-eng/ai-search-algorithm-racing-visualizer/issues)
[![Last Commit](https://img.shields.io/github/last-commit/ibrahimsherif-eng/ai-search-algorithm-racing-visualizer?style=flat-square)](https://github.com/ibrahimsherif-eng/ai-search-algorithm-racing-visualizer/commits/main)

</div>

---

## Overview

**AI Search Algorithm Racing Visualizer** is a single-window desktop application built with **PyQt5** that lets you set up a search problem — a maze, a tree, or an 8-puzzle — and watch classic search algorithms solve it step by step.

The same nine algorithms are implemented consistently across all three problem types, so you can compare how **BFS**, **DFS**, **UCS**, **Greedy Best-First**, **A\***, **DLS**, **IDS**, **Hill Climbing**, and **Beam Search** behave on the exact same problem. The application also includes a **split-screen "race" mode** that runs several algorithms side by side in real time, a **results comparison table**, and a small **rule-based advisor** that recommends an algorithm based on the structure of the current problem.

---

## Table of Contents

- [Why This Project](#why-this-project)
- [Highlights](#highlights)
- [Project Workflow](#project-workflow)
- [System Architecture](#system-architecture)
- [Supported Problems](#supported-problems)
- [Supported Algorithms](#supported-algorithms)
- [AI Components](#ai-components)
- [GUI Overview](#gui-overview)
- [Race Demonstration](#race-demonstration)
- [Solution Visualization](#solution-visualization)
- [Comparison Table](#comparison-table)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Running the Project](#running-the-project)
- [Usage](#usage)
- [Code Design](#code-design)
- [Future Improvements](#future-improvements)
- [Author](#-author)
- [Support](#-support)
- [License](#license)

> Anchor links above match GitHub's auto-generated IDs, including the leading hyphen GitHub adds to headings that start with an emoji (e.g. `## 👨‍💻 Author` → `#-author`).

---

## Why This Project

Search algorithms are usually taught on paper or through static diagrams. This project turns them into something you can **watch, pause, step through, and compare**:

- See the frontier expand cell by cell on a maze, node by node on a tree, or state by state on an 8-puzzle.
- Run several algorithms in parallel panels to see first-hand why BFS explores differently than DFS, or why A* reaches the goal faster than UCS.
- Get quantitative feedback — visited nodes, path length, and elapsed time — instead of just a final answer.

---

## Highlights

<div align="center">

| 🧩 **3** | 🔍 **9** | 🏁 **1** | 🤖 **1** |
|:---:|:---:|:---:|:---:|
| Problem Domains | Search Algorithms | Split-Screen Race Mode | Rule-Based AI Advisor |

</div>

| | |
|---|---|
| 🧩 **3 Problem Domains** | Maze / Grid, 8-Puzzle, and Tree search — all driven by the same algorithm engine |
| 🔍 **9 Search Algorithms** | BFS, DFS, UCS, Greedy, A*, DLS, IDS, Hill Climbing, Beam Search |
| 🏁 **Split-Screen Racing** | Run multiple algorithms simultaneously in independent panels |
| ⚖️ **Built-in Comparison** | One-click table of time, visited nodes, and path length/cost per algorithm |
| 🤖 **Rule-Based AI Advisor** | Suggests a suitable algorithm from the shape of the current maze or tree |
| 💾 **JSON Save/Load** | Persist and reload mazes, trees, and puzzle states |
| 🎛️ **Adjustable Playback Controls** | Step forward/back, play/pause, and an adjustable animation speed slider |

---

## Project Workflow

<div align="center">
<img src="Photos/project_workflow.png" alt="Project workflow" width="800"/>
</div>

The typical flow through the application:

1. **Choose a view mode** — Maze, 8-Puzzle, or Tree — from the view-mode dropdown.
2. **Set up the problem** — place start/goal cells on a maze, load/edit a tree structure, or randomize an 8-puzzle state.
3. **Pick an algorithm and (optionally) its parameters** — e.g. depth limit for DLS, beam width for Beam Search.
4. **Run it** — animate the search step by step with adjustable speed, or step through manually.
5. **Analyze the result** — inspect the path found, or open the Compare / Race / Advisor tools to go deeper.

---

## System Architecture

The application is a **single Python module** (`Racing algorithm.py`) built directly on PyQt5's widget system — there is no separate backend, web layer, or database. It is organized into a few cooperating pieces:

```mermaid
flowchart TD
    A[MainWindow] --> B[Canvas - Maze/Grid]
    A --> C[TreeCanvas]
    A --> D[PuzzleCanvas]
    A --> E[DatasetGenerator]
    B --> F[Grid Search Generators<br/>bfs/dfs/ucs/greedy/astar/dls/ids/hill_climbing/beam_search]
    C --> G[Tree Search Generators<br/>tree_bfs/tree_dfs/tree_ucs/...]
    D --> H[Puzzle Solver<br/>solve_with_algorithm]
    A --> I[AIAgentDialog / analyze_map<br/>rule-based advisor]
    A --> J[CompareDialog]
    A --> K[Split / Race Mode]
```

Each algorithm is implemented as a **Python generator** that `yield`s discrete events (`visit`, `expand`, `frontier`, `path`, `not_found`). `MainWindow` drives these generators with a `QTimer`, repainting the corresponding canvas on every step — this is what produces the step-by-step animation. The three algorithm sets are registered in simple lookup tables (`GRID_ALGO_MAP`, `TREE_ALGO_MAP`, `PUZZLE_ALGO_MAP`), so switching the active algorithm is just a dictionary lookup.

---

## Supported Problems

<table>
<tr>
<td width="33%" align="center">
<img src="Photos/main_interface_maze.png" width="260"/><br/>
<b>Maze / Grid</b><br/>
30×30 grid with walls, a randomly generated perfect maze, and freely placeable start/goal cells.
</td>
<td width="33%" align="center">
<img src="Photos/main_interface_tree.png" width="260"/><br/>
<b>Tree Search</b><br/>
A labeled tree with levels and weighted edges, loadable from a file or generated by default.
</td>
<td width="33%" align="center">
<img src="Photos/main_interface_puzz.png" width="260"/><br/>
<b>8-Puzzle</b><br/>
Classic sliding 8-puzzle with a randomizer, solvability check, and step-by-step solution playback.
</td>
</tr>
</table>

---

## Supported Algorithms

All nine algorithms below are available for every problem type (Maze, Tree, and 8-Puzzle):

| Algorithm | Type | Notes in this implementation |
|---|---|---|
| **BFS** | Uninformed | Explores level by level using a queue |
| **DFS** | Uninformed | Explores using a stack |
| **UCS** | Uninformed | Priority queue on cumulative path cost |
| **DLS** (Depth-Limited Search) | Uninformed | Depth limit configurable via a slider (1–50) |
| **IDS** (Iterative Deepening Search) | Uninformed | Maximum depth configurable via a slider (1–100) |
| **Greedy Best-First** | Informed | Priority queue on heuristic value |
| **A\*** | Informed | Priority queue on cost + heuristic |
| **Hill Climbing** | Local search | Configurable maximum iterations |
| **Beam Search** | Informed | Configurable beam width (1–10) |

For the 8-Puzzle, the heuristic can be switched between **Manhattan Distance** and **Misplaced Tiles** in the puzzle solver dialog. Maze and tree searches that need a heuristic use Manhattan distance (grid) or node depth difference (tree).

---

## AI Components

> These are **rule-based heuristics implemented in plain Python**, not machine-learning models. No training data, model files, or ML libraries are used anywhere in the project.

<div align="center">
<img src="Photos/ai_adviser.png" alt="AI Adviser" width="700"/>
</div>

### AI Adviser (Maze)
The `analyze_map()` function inspects the current grid — wall density, narrow-corridor ratio, start–goal Manhattan distance, and estimated branching factor — and recommends one algorithm (A*, IDS, UCS, Greedy, or BFS) with a short textual justification for the choice.

### AI Agent (Tree)
`AIAgentDialog` analyzes the loaded tree structure (node count, edge count, depth levels, branching factor) and suggests BFS for large/high-branching trees or DFS for small ones.

<div align="center">
<img src="Photos/problem_analysis.png" alt="Problem analysis dialog" width="700"/>
</div>

### Problem Analysis (8-Puzzle)
For the current puzzle state, the application computes the Manhattan distance, the number of misplaced tiles, and whether the state is solvable, and lists suitable algorithms based on those values.

---

## GUI Overview

The main window is split into a large canvas area on the left and a control panel on the right containing:

- A **view-mode selector** (Maze / 8-Puzzle / Tree)
- Mode-specific tool groups (e.g. 8-Puzzle tools for randomize/reset/step, Tree tools for editing nodes)
- An **algorithm selector** with a settings button for algorithm-specific parameters (depth limit, beam width, iterations)
- **Playback controls**: Start, Reset, Step forward/back, and a speed slider
- An **Analysis & Compare** group with **Compare** (results table) and **Split** (race mode) buttons

---

## Race Demonstration

<table>
<tr>
<td width="33%" align="center"><img src="Photos/racing_maze.png" width="260"/><br/><b>Maze race</b></td>
<td width="33%" align="center"><img src="Photos/racing_tree.png" width="260"/><br/><b>Tree race</b></td>
<td width="33%" align="center"><img src="Photos/racing_puzzle.png" width="260"/><br/><b>Puzzle race</b></td>
</tr>
</table>

Clicking **Split** opens a checklist of the nine algorithms; selecting several of them splits the canvas into one panel per algorithm, each labeled with a 🏁 flag. **Start All**, **Pause All**, and **Reset All** controls run every selected algorithm on the same problem simultaneously, so you can watch them race toward the same goal in real time. Racing is available in Maze, Tree, and 8-Puzzle mode.

---

## Solution Visualization

<table>
<tr>
<td width="33%" align="center"><img src="Photos/maze_solve.png" width="260"/><br/><b>Maze solution</b></td>
<td width="33%" align="center"><img src="Photos/tree_solve.png" width="260"/><br/><b>Tree solution</b></td>
<td width="33%" align="center"><img src="Photos/Puzzle_solve.png" width="260"/><br/><b>Puzzle solution</b></td>
</tr>
</table>

Once an algorithm finds a goal, the resulting path is highlighted on the canvas (the solved cell sequence on a maze, the path of nodes on a tree, or the tile-move sequence on the 8-puzzle), and can be stepped through forward and backward.

---

## Comparison Table

Besides racing, a **Compare** button runs BFS, DFS, UCS, Greedy, and A* sequentially on the current maze and opens a table with each algorithm's elapsed time, number of visited nodes, and resulting path length. This comparison mode is currently available for the Maze/Grid view only.

---

## Project Structure

```
Racing Algorithm - Copy/
├── Racing algorithm.py     # Single-file PyQt5 application (entry point)
├── LICENSE                 # MIT License
└── Photos/                 # Screenshots referenced in this README
    ├── project_interface.png
    ├── project_workflow.png
    ├── main_interface_maze.png
    ├── main_interface_tree.png
    ├── main_interface_puzz.png
    ├── racing_maze.png
    ├── racing_tree.png
    ├── racing_puzzle.png
    ├── maze_solve.png
    ├── tree_solve.png
    ├── Puzzle_solve.png
    ├── problem_analysis.png
    └── ai_adviser.png
```

> **Note:** the entire application currently lives in a single Python file. There are no separate modules, packages, or configuration files.

---

## Requirements

- **Python 3.x**
- **PyQt5**

The script only otherwise relies on the Python standard library (`sys`, `time`, `heapq`, `random`, `json`, `math`, `copy`, `os`, `collections.deque`) — no other third-party packages are required.

---

## Installation

```bash
git clone https://github.com/ibrahimsherif-eng/ai-search-algorithm-racing-visualizer.git
cd "Racing Algorithm - Copy"
pip install PyQt5
```

---

## Running the Project

```bash
python "Racing algorithm.py"
```

This launches the `MainWindow`, defaulting to the Maze view on a 30×30 grid.

---

## Usage

1. Launch the app with the command above.
2. Select a **view mode** (Maze, 8-Puzzle, or Tree) from the dropdown.
3. Set up the problem — place start/goal on the maze, load or edit a tree, or randomize the puzzle.
4. Choose an algorithm from the algorithm dropdown, and configure its parameters if prompted (DLS depth, IDS max depth, Hill Climbing iterations, Beam Search width).
5. Press **Start** to animate the search, or use the step controls to advance manually. Adjust the speed slider to control animation speed.
6. Use **Compare** for a results table (Maze only), or **Split** to race multiple algorithms against each other.
7. Use **Save**/**Load** (via the file dialog) to persist or reload a maze, tree, or puzzle setup as JSON.

---

## Code Design

The project favors a small set of consistent conventions rather than formal design-pattern classes:

- **Generator-based algorithms** — every search algorithm (grid, tree, and puzzle variants) is a Python generator that yields step events (`visit`, `expand`, `frontier`, `path`, `not_found`), letting `MainWindow` drive the animation with a single `QTimer` loop regardless of which algorithm is active.
- **Algorithm dispatch tables** — `GRID_ALGO_MAP`, `TREE_ALGO_MAP`, and `PUZZLE_ALGO_MAP` map algorithm names to their generator functions, so adding or selecting an algorithm doesn't require branching logic elsewhere in the UI code.
- **Qt signals for cross-widget updates** — `Canvas`, `TreeCanvas`, and `PuzzleCanvas` each expose a `start_goal_changed` PyQt signal that `MainWindow` listens to, keeping canvas state changes decoupled from the main window's response logic.
- **Static factory methods for test data** — `DatasetGenerator` centralizes the creation of default and minimal mazes, trees, puzzles, and grids behind static methods.

---

## Future Improvements

Potential directions not currently implemented in the codebase:

- Persisting comparison/race results to a file
- Additional heuristics beyond Manhattan distance and misplaced tiles
- Support for custom, user-defined puzzle sizes beyond the 3×3 8-puzzle

---

## 👨‍💻 Author

**Ibrahim Sherif**
Machine Learning Engineer

GitHub: [https://github.com/ibrahimsherif-eng](https://github.com/ibrahimsherif-eng)
LinkedIn: _add your LinkedIn URL here_

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.
Your support helps more students and developers discover the project.

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

⭐ If you found this project useful, consider giving it a Star.

Made with ❤️ using Python, PyQt5, and classical AI search algorithms.

</div>
