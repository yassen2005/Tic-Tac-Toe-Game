import tkinter as tk
from tkinter import messagebox
import math
import random

class XOGame:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("XO Game - AI Agent")
        self.window.configure(bg='#2c3e50')
        
        self.board = [' '] * 9
        self.player = 'X'
        self.ai = 'O'
        self.buttons = []
        self.game_over = False
        
        # Difficulty variable
        self.difficulty = tk.StringVar(value="Hard")
        
        self.create_gui()
    
    def create_gui(self):
        """Create game interface"""
        # Title
        title = tk.Label(
            self.window, 
            text="🎮 XO Game with AI Agent",
            font=('Arial', 16, 'bold'),
            bg='#2c3e50',
            fg='#ecf0f1'
        )
        title.pack(pady=10)
        
        # Players information
        info = tk.Label(
            self.window,
            text="You: X  |  Computer: O",
            font=('Arial', 12),
            bg='#2c3e50',
            fg='#95a5a6'
        )
        info.pack(pady=5)
        
        # Board frame
        board_frame = tk.Frame(self.window, bg='#2c3e50')
        board_frame.pack(pady=10)
        
        # Difficulty selection
        diff_frame = tk.Frame(self.window, bg='#2c3e50')
        diff_frame.pack(pady=5)
        
        tk.Label(diff_frame, text="Difficulty:", font=('Arial', 12), bg='#2c3e50', fg='#ecf0f1').pack(side=tk.LEFT, padx=5)
        
        modes = [("Easy", "Easy"), ("Medium", "Medium"), ("Hard", "Hard")]
        for text, mode in modes:
            tk.Radiobutton(diff_frame, text=text, variable=self.difficulty, value=mode,
                          bg='#2c3e50', fg='#ecf0f1', selectcolor='#2c3e50',
                          activebackground='#2c3e50', activeforeground='#ecf0f1').pack(side=tk.LEFT, padx=5)
        
        # Create buttons
        for i in range(9):
            btn = tk.Button(
                board_frame,
                text='',
                font=('Arial', 20, 'bold'),
                width=4,
                height=2,
                bg='#34495e',
                fg='#ecf0f1',
                activebackground='#4a5f7f',
                command=lambda idx=i: self.player_move(idx)
            )
            btn.grid(row=i//3, column=i%3, padx=2, pady=2)
            self.buttons.append(btn)
        
        # Reset button
        reset_btn = tk.Button(
            self.window,
            text="🔄 New Game",
            font=('Arial', 10, 'bold'),
            bg='#27ae60',
            fg='white',
            activebackground='#229954',
            padx=10,
            pady=5,
            command=self.reset_game
        )
        reset_btn.pack(pady=10)
    
    def check_winner(self, board, player):
        """Check for winner"""
        win_patterns = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]              # Diagonals
        ]
        for pattern in win_patterns:
            if all(board[i] == player for i in pattern):
                return True
        return False
    
    def is_board_full(self, board):
        """Check if board is full"""
        return ' ' not in board
    
    def get_empty_cells(self, board):
        """Get empty cells"""
        return [i for i in range(9) if board[i] == ' ']
    
    def minimax(self, board, depth, is_maximizing):
        """
        Minimax Algorithm - The core AI algorithm
        """
        # Check terminal states
        if self.check_winner(board, self.ai):
            return 10 - depth
        if self.check_winner(board, self.player):
            return depth - 10
        if self.is_board_full(board):
            return 0
        
        if is_maximizing:
            max_score = -math.inf
            for cell in self.get_empty_cells(board):
                board[cell] = self.ai
                score = self.minimax(board, depth + 1, False)
                board[cell] = ' '
                max_score = max(score, max_score)
            return max_score
        else:
            min_score = math.inf
            for cell in self.get_empty_cells(board):
                board[cell] = self.player
                score = self.minimax(board, depth + 1, True)
                board[cell] = ' '
                min_score = min(score, min_score)
            return min_score
    
    def get_best_move(self):
        """AI chooses the best move based on difficulty"""
        difficulty = self.difficulty.get()
        
        if difficulty == "Easy":
            return self.get_random_move()
        elif difficulty == "Medium":
            return self.get_medium_move()
        else: # Hard
            return self.get_hard_move()

    def get_random_move(self):
        """Easy mode: Random move"""
        empty_cells = self.get_empty_cells(self.board)
        if empty_cells:
            return random.choice(empty_cells)
        return None

    def get_medium_move(self):
        """Medium mode: Win -> Block -> Random"""
        # 1. Check if AI can win
        for cell in self.get_empty_cells(self.board):
            self.board[cell] = self.ai
            if self.check_winner(self.board, self.ai):
                self.board[cell] = ' '
                return cell
            self.board[cell] = ' '
            
        # 2. Check if Player receives a win (Block)
        for cell in self.get_empty_cells(self.board):
            self.board[cell] = self.player
            if self.check_winner(self.board, self.player):
                self.board[cell] = ' '
                return cell
            self.board[cell] = ' '
            
        # 3. Random move
        return self.get_random_move()

    def get_hard_move(self):
        """Hard mode: Minimax"""
        best_score = -math.inf
        best_move = None
        
        for cell in self.get_empty_cells(self.board):
            self.board[cell] = self.ai
            score = self.minimax(self.board, 0, False)
            self.board[cell] = ' '
            
            if score > best_score:
                best_score = score
                best_move = cell
        
        return best_move
    
    def update_button(self, index, player):
        """Update button"""
        color = '#e74c3c' if player == 'X' else '#3498db'
        self.buttons[index].config(text=player, fg=color, state='disabled')
    
    def player_move(self, index):
        """Player's move"""
        if self.game_over or self.board[index] != ' ':
            return
        
        # Player plays
        self.board[index] = self.player
        self.update_button(index, self.player)
        
        # Check for win
        if self.check_winner(self.board, self.player):
            self.game_over = True
            messagebox.showinfo("Game Result", "🎉 Congratulations! You Won!")
            return
        
        if self.is_board_full(self.board):
            self.game_over = True
            messagebox.showinfo("Game Result", "⚖️ It's a Draw!")
            return
        
        # Computer plays
        self.window.after(500, self.ai_move)
    
    def ai_move(self):
        """AI's move"""
        if self.game_over:
            return
        
        move = self.get_best_move()
        self.board[move] = self.ai
        self.update_button(move, self.ai)
        
        # Check for win
        if self.check_winner(self.board, self.ai):
            self.game_over = True
            messagebox.showinfo("Game Result", "🤖 Computer Wins!")
            return
        
        if self.is_board_full(self.board):
            self.game_over = True
            messagebox.showinfo("Game Result", "⚖️ It's a Draw!")
            return
    
    def reset_game(self):
        """Reset the game"""
        self.board = [' '] * 9
        self.game_over = False
        
        for btn in self.buttons:
            btn.config(text='', state='normal', fg='#ecf0f1')
    
    def run(self):
        """Run the game"""
        self.window.mainloop()


# Run the game
if __name__ == "__main__":
    game = XOGame()
    game.run()
    