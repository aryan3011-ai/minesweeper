import tkinter as tk
import random

class Cell(tk.Button):
    def __init__(self, master, x, y, game):
        super().__init__(master, width=2, height=1, command=self.left_click)
        self.x, self.y = x, y
        self.game = game
        self.is_mine = False
        self.revealed = False
        self.flagged = False
        self.bind('<Button-3>', self.right_click)
        self.grid(row=x, column=y)
        self.config(font=('Courier', 12), relief=tk.RAISED)

    def left_click(self):
        if self.revealed or self.flagged:
            return
        if self.is_mine:
            self.config(text='*', bg='black', fg='red', relief=tk.SUNKEN)
            self.game.end_game(False)
        else:
            self.reveal_cell()
            if self.game.check_win():
                self.game.end_game(True)

    def right_click(self, event):
        # minimal flag logic with a small dot, no colors or emojis
        if self.revealed:
            return
        if not self.flagged:
            self.config(text='.', fg='black')
            self.flagged = True
        else:
            self.config(text='')
            self.flagged = False

    def reveal_cell(self):
        if self.revealed:
            return
        self.revealed = True
        count = self.game.count_adjacent_mines(self.x, self.y)
        self.config(relief=tk.SUNKEN, bg='gray80')
        if count > 0:
            self.config(text=str(count), fg='black')
        else:
            for nx, ny in self.game.adjacent_cells(self.x, self.y):
                self.game.cells[nx][ny].reveal_cell()

class Minesweeper(tk.Tk):
    def __init__(self, rows=10, cols=10, mines=20):
        super().__init__()
        self.title('MINESWPR')
        self.rows, self.cols, self.mines = rows, cols, mines
        self.cells = [[Cell(self, r, c, self) for c in range(cols)] for r in range(rows)]
        self.place_mines()
        self.game_over = False

    def place_mines(self):
        placed = 0
        while placed < self.mines:
            x, y = random.randint(0, self.rows-1), random.randint(0, self.cols-1)
            cell = self.cells[x][y]
            if not cell.is_mine:
                cell.is_mine = True
                placed += 1

    def adjacent_cells(self, x, y):
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                nx, ny = x+dx, y+dy
                if 0 <= nx < self.rows and 0 <= ny < self.cols and (dx != 0 or dy != 0):
                    yield nx, ny

    def count_adjacent_mines(self, x, y):
        return sum(1 for nx, ny in self.adjacent_cells(x, y) if self.cells[nx][ny].is_mine)

    def end_game(self, won):
        self.game_over = True
        # Reveal all mines plainly with '*'
        for row in self.cells:
            for cell in row:
                if cell.is_mine:
                    cell.config(text='*', bg='black', fg='red', relief=tk.SUNKEN)
        # No message popup, no color celebration or warnings

    def check_win(self):
        for row in self.cells:
            for cell in row:
                if not cell.is_mine and not cell.revealed:
                    return False
        return True

if __name__ == '__main__':
    Minesweeper().mainloop()