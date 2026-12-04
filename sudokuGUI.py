import time
import tkinter as tk
from tkinter import filedialog, messagebox

backtracks_count = 0  # global variable to count backtracks
recursive_calls_count = 0 # global variable to count recursive calls

# Reading the Sudoku puzzle
# This function loads a puzzle from a text/CSV file.
# It expects 9 lines with 9 numbers each (0 means empty).
def read_grid(filename):
    grid = []
    with open(filename, "r") as f:
        for line in f:
            #remove commas if the file uses CSV format
            line = line.strip().replace(",", " ").split()
            #validation if line does not have 9 numbers
            if len(line) != 9:
                raise ValueError("Each row must have 9 numbers.")
            row = [int(x) for x in line]
            grid.append(row)
    return grid

# Check if a number can be placed in a cell
# Constrains checking: This checks row, column, and 3x3 block.
def valid(grid, r, c, val):
    # check row
    for cc in range(9):
        if grid[r][cc] == val:
            return False
    # check column
    for rr in range(9):
        if grid[rr][c] == val:
            return False
    # check 3x3 block
    br = (r // 3) * 3
    bc = (c // 3) * 3
    for rr in range(br, br + 3):
        for cc in range(bc, bc + 3):
            if grid[rr][cc] == val:
                return False
    return True

# MRV heuristic: find the cell with the fewest legal values
# This helps reduce branching by picking one with the smallest domain.
def find_mrv_cell(grid):
    smallest_domain = None
    smallest_size = 9999  # just a big number so first domain is always smaller

    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:  # only look at empty cells
                options = []
                # check which numbers can go here
                for num in range(1, 10):
                    if valid(grid, r, c, num):
                        options.append(num)

                # empty domain means no solution possible = dead end 
                if len(options) == 0:
                    return (r, c, options)  # return immediately if no options
                
                # MRV: keep the cell with the smallest domain
                if len(options) < smallest_size:
                    smallest_size = len(options)
                    smallest_domain = (r, c, options)
    return smallest_domain

# Normal backtracking solver (no animation) with metrics
def solve(grid):
    global backtracks_count, recursive_calls_count
    recursive_calls_count += 1
    cell = find_mrv_cell(grid)
    if cell is None:
        # no empty cells left == solved
        return True
    r, c, domain = cell

    # try each value in the domain
    for val in domain:
        if valid(grid, r, c, val):
            grid[r][c] = val
            if solve(grid):
                return True
            # backtrack
            grid[r][c] = 0
            backtracks_count += 1
    return False

# Animated solver (updates GUI as it goes)
def solve_animated(grid, gui, delay=0.02):
    global backtracks_count, recursive_calls_count
    recursive_calls_count += 1
    cell = find_mrv_cell(grid)
    if cell is None:
        return True  # no empty cells left == solved

    r, c, domain = cell

    # highlight the MRV cell (yellow)
    gui.highlight_cell(r, c, "yellow")
    time.sleep(delay)

    # try each value in the domain
    for val in domain:
        if valid(grid, r, c, val):
            # place the value
            grid[r][c] = val
            gui.cells[r][c].delete(0, tk.END)
            gui.cells[r][c].insert(0, str(val))

            # highlight successful placement (green)
            gui.highlight_cell(r, c, "lightgreen")
            time.sleep(delay)

            # recursive call
            if solve_animated(grid, gui, delay):
                return True

            # backtrack (red)
            grid[r][c] = 0
            gui.cells[r][c].delete(0, tk.END)
            gui.highlight_cell(r, c, "red")
            backtracks_count += 1
            time.sleep(delay)

    # reset cell colour when leaving it
    gui.highlight_cell(r, c, "white")
    return False

# GUI class for Sudoku
class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver")
        # initialize the grid = create the 9x9 list for internal grid (all zeros)
        self.grid = []
        for _ in range(9):
            row = []
            for _ in range(9):
                row.append(0)
            self.grid.append(row)

        # initialize cells = create the 9x9 list for GUI cells (all blank)
        self.cells = []
        for r in range(9):
            row = []
            for c in range(9):
                row.append(None)    # placeholder
            self.cells.append(row)
        self.make_grid()
        self.make_buttons()

    # highlight a cell with a colour
    def highlight_cell(self, r, c, color):
        self.cells[r][c].config(bg=color)
        self.root.update()  # force GUI refresh

    # build the 9x9 grid using 3x3 frames (for thick borders)
    def make_grid(self):
        # main frame that holds everything
        main = tk.Frame(self.root)
        main.grid(row=0, column=0, pady=10, padx=10, sticky="nsew")

        # I want a 3x3 matrix to store the block frames. doing step by step to make it clear.
        block_frames = []
        for br in range(3):
            row = []
            for bc in range(3):
                # create the actual frame right here
                frame = tk.Frame(main, bd=3, relief="solid")  # thick border for Sudoku block
                frame.grid(row=br, column=bc, padx=5, pady=5)
                row.append(frame)
            block_frames.append(row)

        # Now place the 9x9 entry inside the correct block frame.
        # Each block frame holds a 3x3 mini-grid.
        for r in range(9):
            for c in range(9):
                block_r = r // 3   # which block row (0–2)
                block_c = c // 3   # which block column (0–2)

                # create the entry and style it
                e = tk.Entry(block_frames[block_r][block_c], width=2, font=("Arial", 18), justify="center")

                # place inside the 3x3 block
                e.grid(row=r % 3, column=c % 3, padx=2, pady=2)

                # store reference so solver can update it
                self.cells[r][c] = e


    # buttons for loading and solving
    def make_buttons(self):
        btn_frame = tk.Frame(self.root)
        btn_frame.grid(row=1, column=0, pady=10)

        # button to load a puzzle from file
        load_btn = tk.Button(btn_frame, text="Load Puzzle", command=self.load_file)
        load_btn.grid(row=0, column=0, padx=10)

        # instant solver button (no animation)
        solve_fast_btn = tk.Button(btn_frame, text="Solve (Instant)", command=lambda: self.run_solver(animated=False))
        solve_fast_btn.grid(row=0, column=1, padx=10)

        # animated solver button
        solve_anim_btn = tk.Button(btn_frame, text="Solve (Animated)", command=lambda: self.run_solver(animated=True))
        solve_anim_btn.grid(row=0, column=2, padx=10)

    # reset all cell backgrounds to white
    def clear_backgrounds(self):
        for r in range(9):
            for c in range(9):
                self.cells[r][c].config(bg="white")

    # load puzzle from file
    def load_file(self):
        filename = filedialog.askopenfilename(
            title="Select Sudoku File",
            filetypes=[("Text files", "*.txt"), ("CSV files", "*.csv")]
        )
        if not filename:
            return

        self.clear_backgrounds()

        grid = read_grid(filename)

        # fill GUI with numbers
        for r in range(9):
            for c in range(9):
                self.cells[r][c].delete(0, tk.END)
                if grid[r][c] != 0:
                    self.cells[r][c].insert(0, str(grid[r][c]))

        self.grid = grid

    # solve button
    def run_solver(self, animated=False):
        global backtracks_count, recursive_calls_count
        backtracks_count = 0
        recursive_calls_count = 0
        # clear colors before solving (animated solver uses colours)
        self.clear_backgrounds()
        
        # read GUI values into the internal grid = self.grid
        for r in range(9):
            for c in range(9):
                val = self.cells[r][c].get()
                self.grid[r][c] = int(val) if val else 0
        # measure time taken to solve
        start = time.time()
        # choose which solver to run
        if animated:
            ok = solve_animated(self.grid, self)
        else:
            ok = solve(self.grid)
        # measure time taken to solve
        end = time.time()
        elapsed = end - start
        # if solved, update GUI (animated solver already updates during solving)
        if ok:
            if not animated:
                # instant solver needs to update GUI manually
                for r in range(9):
                    for c in range(9):
                        self.cells[r][c].delete(0, tk.END)
                        self.cells[r][c].insert(0, str(self.grid[r][c]))

            messagebox.showinfo("Solved", f"Sudoku solved\n\nTime: {elapsed:.4f} seconds\n"
                f"Recursive calls: {recursive_calls_count}\n"
                f"Backtracks: {backtracks_count}")
        else:
            messagebox.showerror("Error", "No solution found.")

# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    gui = SudokuGUI(root)
    root.mainloop()
