import tkinter as tk
import random

def create_memory_game():
    root = tk.Tk()
    root.title("Memory Puzzle Game")

    symbols = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'] * 2
    random.shuffle(symbols)

    buttons = {}
    first_click = None
    second_click = None
    matched_pairs = 0
    time_left = 60 
    
    timer_label = tk.Label(root, text=f"Time Left: {time_left}", font=("Helvetica", 14))
    timer_label.grid(row=4, columnspan=4, pady=10)

    def game_over(message):
        nonlocal first_click, second_click
        for button in buttons.values():
            button.config(state=tk.DISABLED)
        game_over_label = tk.Label(root, text=message, font=("Helvetica", 20, "bold"))
        game_over_label.grid(row=5, columnspan=4, pady=10)
        first_click = None
        second_click = None

    def update_timer():
        nonlocal time_left
        if time_left > 0 and matched_pairs != len(symbols) // 2:
            time_left -= 1
            timer_label.config(text=f"Time Left: {time_left}")
            root.after(1000, update_timer)
        elif matched_pairs != len(symbols) // 2:
            game_over("Time's Up!")

    def flip_back(first, second):
        nonlocal first_click, second_click
        buttons[first].config(text=" ")
        buttons[second].config(text=" ")
        first_click = None
        second_click = None
        
    def card_click(row, col):
        nonlocal first_click, second_click, matched_pairs
        
        current_button = buttons[(row, col)]
        button_index = row * 4 + col
        current_symbol = symbols[button_index]
        
        if current_button['text'] != ' ' or second_click:
            return
        
        current_button.config(text=current_symbol)
        
        if first_click is None:
            first_click = (row, col)
        else:
            second_click = (row, col)
            
            first_symbol = buttons[first_click]['text']
            second_symbol = buttons[second_click]['text']
            
            if first_symbol == second_symbol:
                matched_pairs += 1
                buttons[first_click].config(state=tk.DISABLED)
                buttons[second_click].config(state=tk.DISABLED)
                first_click = None
                second_click = None
                if matched_pairs == len(symbols) // 2:
                    game_over("You Win!")
            else:
                root.after(1000, lambda: flip_back(first_click, second_click))

    def create_cards():
        for i in range(4):
            for j in range(4):
                button = tk.Button(root, text=" ", width=5, height=2,
                                   command=lambda r=i, c=j: card_click(r, c))
                button.grid(row=i, column=j, padx=5, pady=5)
                buttons[(i, j)] = button

    create_cards()
    update_timer()
    root.mainloop()

if __name__ == "__main__":
    create_memory_game()