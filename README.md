# Sudoku Solver (Backtracking + MRV + Tkinter GUI)
This project is a simple Sudoku solver written in Python. It uses a Tkinter GUI so you can load a puzzle, watch the solver work step‑by‑step, or solve it instantly. With animated solver you can understand how backtracking works and how the MRV (Minimum Remaining Values) heuristic can speed things up.

## Features
- Load Sudoku puzzles from .txt or .csv files
- Two solving modes:
    - Solve (Animated) – shows each step of the backtracking process
    - Solve (Instant) – solves the puzzle immediately
- MRV heuristic to pick the next cell with the fewest legal values
- Colour‑coded animation:
    ~ Yellow = MRV-selected cell
    ~ Green = valid placement
    ~ Red = backtracking
    ~ White = reset
- Simple Tkinter interface with proper 3x3 block layout

## How to Run
1. Install Python 3 if you don't have it.
2. Save the script as sudokuGUI.py.
3. Run it from a terminal: `python sudokuGUI.py`
A window will open with the Sudoku grid and buttons.

## Loading a Puzzle
Select 'Load Puzzle' button and choose a .txt or .csv file.
The file must contain 9 lines with 9 numbers each.
Use 0 for empty cells.
Example:
```
5 3 0 0 7 0 0 0 0
6 0 0 1 9 5 0 0 0
0 9 8 0 0 0 0 6 0
8 0 0 0 6 0 0 0 3
4 0 0 8 0 3 0 0 1
7 0 0 0 2 0 0 0 6
0 6 0 0 0 0 2 8 0
0 0 0 4 1 9 0 0 5
0 0 0 0 8 0 0 7 9
```

## Solving Modes
1. Solve (Animated)
Shows the solver working step‑by‑step.
You can see:
- which cell MRV picks
- which numbers are tried
- where backtracking happens
This is slower but useful for understanding the algorithm. It uses time.sleep(), so it's intentionally slower. 

2. Solve (Instant)
Runs the same algorithm but without animation.
The solution appears immediately.

## How the Solver Works
The solver uses backtracking, which means:
1. Find an empty cell.
2. Try a number that doesn't break Sudoku rules.
3. Move to the next empty cell.
4. If stuck, go back and try a different number.

To make this faster, it uses MRV (Minimum Remaining Values):
- It checks all empty cells.
- For each one, it calculates which numbers are allowed.
- It picks the cell with the smallest number of legal options.
This reduces branching and speeds up solving.

If the puzzle has no solution, you'll get an error message.

## Matrics and Performance
The solver also tracks:
- Execution time (seconds)
- Number of recursive calls
- Number of backtracks

These metrics are shown in a popup after solving and are useful for analysing how well backtracking with MRV performs on different puzzle difficulties.

## File Structure
- `sudokuGUI.py` – main program
- Puzzle files (`.txt` or `.csv`) – optional input