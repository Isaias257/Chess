import tkinter as tk
from tkinter import font
import copy

# --- 1. Import the openings library ---
# The OPENING_FAMILIES dictionary is now in a separate file
from openings_library import OPENING_FAMILIES

# --- 2. Board Representation (Same as before) ---
STARTING_BOARD = [
    ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],  # 8
    ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],  # 7
    ['.', '.', '.', '.', '.', '.', '.', '.'],  # 6
    ['.', '.', '.', '.', '.', '.', '.', '.'],  # 5
    ['.', '.', '.', '.', '.', '.', '.', '.'],  # 4
    ['.', '.', '.', '.', '.', '.', '.', '.'],  # 3
    ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],  # 2
    ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']  # 1
]

# --- 3. Unicode Piece Symbols (Same as before) ---
PIECE_SYMBOLS = {
    'P': '\u2659', 'N': '\u2658', 'B': '\u2657', 'R': '\u2656', 'Q': '\u2655', 'K': '\u2654',
    'p': '\u265F', 'n': '\u265E', 'b': '\u265D', 'r': '\u265C', 'q': '\u265B', 'k': '\u265A',
    '.': ''
}


# --- 4. Chess Logic Functions (Same as before) ---
def parse_move(uci_move):
    try:
        col_map = {'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4, 'f': 5, 'g': 6, 'h': 7}
        row_map = {'1': 7, '2': 6, '3': 5, '4': 4, '5': 3, '6': 2, '7': 1, '8': 0}
        from_col = col_map[uci_move[0]]
        from_row = row_map[uci_move[1]]
        to_col = col_map[uci_move[2]]
        to_row = row_map[uci_move[3]]
        promotion_piece = uci_move[4] if len(uci_move) == 5 else None
        return (from_row, from_col), (to_row, to_col), promotion_piece
    except Exception:
        return None, None, None


def make_move(board, uci_move):
    new_board = copy.deepcopy(board)
    (from_row, from_col), (to_row, to_col), promotion = parse_move(uci_move)
    if from_row is None:
        return new_board

    piece_to_move = new_board[from_row][from_col]

    # Handle Castling
    if piece_to_move == 'K':
        if uci_move == 'e1g1':
            new_board[7][6] = 'K';
            new_board[7][4] = '.'
            new_board[7][5] = 'R';
            new_board[7][7] = '.'
            return new_board
        if uci_move == 'e1c1':
            new_board[7][2] = 'K';
            new_board[7][4] = '.'
            new_board[7][3] = 'R';
            new_board[7][0] = '.'
            return new_board
    if piece_to_move == 'k':
        if uci_move == 'e8g8':
            new_board[0][6] = 'k';
            new_board[0][4] = '.'
            new_board[0][5] = 'r';
            new_board[0][7] = '.'
            return new_board
        if uci_move == 'e8c8':
            new_board[0][2] = 'k';
            new_board[0][4] = '.'
            new_board[0][3] = 'r';
            new_board[0][0] = '.'
            return new_board

    # General Move
    new_board[to_row][to_col] = piece_to_move
    new_board[from_row][from_col] = '.'

    # Handle Promotion
    if promotion:
        if piece_to_move == 'P' and to_row == 0:
            new_board[to_row][to_col] = promotion.upper()
        elif piece_to_move == 'p' and to_row == 7:
            new_board[to_row][to_col] = promotion.lower()

    # Handle En Passant
    if (piece_to_move == 'P' or piece_to_move == 'p') and \
            from_col != to_col and new_board[to_row][to_col] == '.':
        if piece_to_move == 'P':
            new_board[to_row + 1][to_col] = '.'
        else:
            new_board[to_row - 1][to_col] = '.'

    return new_board


# --- 5. The Main GUI Application Class (Same as v9) ---

class ChessTrainerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Chess Opening Trainer")
        self.root.geometry("800x600")

        # --- State Variables ---
        self.board = copy.deepcopy(STARTING_BOARD)
        self.current_line_moves = []
        self.current_line_name = "None"
        self.user_color = 'w'
        self.current_move_index = 0
        self.is_practice_active = False
        self.selected_square = None
        self.last_move_uci = None
        self.hint_view_coords = []
        self.memorization_mode = tk.BooleanVar(value=False)
        self.after_id = None

        # --- GUI Fonts ---
        self.piece_font = font.Font(family="Arial", size=36)
        self.label_font = font.Font(family="Arial", size=14)
        self.coord_font = font.Font(family="Arial", size=10, weight="bold")

        # --- Setup Menubar ---
        self.setup_menus()

        # --- Main Layout using .grid() ---
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # 1. Control Frame (Top)
        control_frame = tk.Frame(root, pady=10)
        control_frame.grid(row=0, column=0, columnspan=2, sticky="ew")

        self.color_var = tk.StringVar(root)
        color_options = ["Practice as White", "Practice as Black"]
        self.color_var.set(color_options[0])
        color_menu = tk.OptionMenu(control_frame, self.color_var, *color_options,
                                   command=self.set_color)
        color_menu.pack(side="left", padx=10)

        self.memo_mode_check = tk.Checkbutton(
            control_frame,
            text="Memorization Mode",
            variable=self.memorization_mode,
            font=self.label_font,
            command=self.on_toggle_memorization_mode
        )
        self.memo_mode_check.pack(side="left", padx=10)

        self.start_button = tk.Button(control_frame, text="Start/Reset",
                                      command=self.start_practice, font=self.label_font)
        self.start_button.pack(side="right", padx=5)

        self.undo_button = tk.Button(control_frame, text="Undo",
                                     command=self.undo_move, font=self.label_font)
        self.undo_button.pack(side="right", padx=5)

        self.hint_button = tk.Button(control_frame, text="Hint",
                                     command=self.show_hint_button, font=self.label_font)
        self.hint_button.pack(side="right", padx=5)

        # 2. Main Display Frame (Middle)
        main_display_frame = tk.Frame(root)
        main_display_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        main_display_frame.grid_rowconfigure(0, weight=1)
        main_display_frame.grid_columnconfigure(0, weight=1)
        main_display_frame.grid_columnconfigure(1, weight=0)

        # --- 3. Board Frame (Inside main display) ---
        self.board_frame = tk.Frame(main_display_frame)
        self.board_frame.grid(row=0, column=0, sticky="nsew")
        self.board_frame.bind("<Configure>", self.on_board_resize)

        for i in range(10):
            weight = 1 if 1 <= i <= 8 else 0
            self.board_frame.grid_rowconfigure(i, weight=weight)
            self.board_frame.grid_columnconfigure(i, weight=weight)

        self.rank_labels_left = []
        self.rank_labels_right = []
        self.file_labels_top = []
        self.file_labels_bottom = []

        for i in range(8):
            lbl_l = tk.Label(self.board_frame, text="", font=self.coord_font)
            lbl_r = tk.Label(self.board_frame, text="", font=self.coord_font)
            lbl_l.grid(row=i + 1, column=0, sticky="nsew", padx=5)
            lbl_r.grid(row=i + 1, column=9, sticky="nsew", padx=5)
            self.rank_labels_left.append(lbl_l)
            self.rank_labels_right.append(lbl_r)

            lbl_t = tk.Label(self.board_frame, text="", font=self.coord_font)
            lbl_b = tk.Label(self.board_frame, text="", font=self.coord_font)
            lbl_t.grid(row=0, column=i + 1, sticky="nsew", pady=5)
            lbl_b.grid(row=9, column=i + 1, sticky="nsew", pady=5)
            self.file_labels_top.append(lbl_t)
            self.file_labels_bottom.append(lbl_b)

        self.board_squares = []
        for r in range(8):
            row_list = []
            for c in range(8):
                btn = tk.Button(
                    self.board_frame,
                    text="",
                    font=self.piece_font,
                    command=lambda r=r, c=c: self.on_square_click(r, c)
                )
                btn.grid(row=r + 1, column=c + 1, sticky="nsew")
                row_list.append(btn)
            self.board_squares.append(row_list)

        # 4. Side Panel Frame (Same as before)
        side_panel_frame = tk.Frame(main_display_frame, width=250, relief=tk.GROOVE, borderwidth=2)
        side_panel_frame.grid(row=0, column=1, sticky="ns", padx=(10, 0))
        side_panel_frame.pack_propagate(False)

        history_label = tk.Label(side_panel_frame, text="Move History", font=self.label_font)
        history_label.pack(pady=5)

        listbox_frame = tk.Frame(side_panel_frame)
        listbox_frame.pack(fill="both", expand=True, padx=5, pady=5)

        self.move_history_listbox = tk.Listbox(listbox_frame, height=20, font=("Arial", 12))
        scrollbar = tk.Scrollbar(listbox_frame, orient="vertical", command=self.move_history_listbox.yview)
        self.move_history_listbox.config(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        self.move_history_listbox.pack(side="left", fill="both", expand=True)

        # 5. Status Frame (Same as before)
        status_frame = tk.Frame(root, pady=10, relief=tk.GROOVE, borderwidth=2)
        status_frame.grid(row=2, column=0, columnspan=2, sticky="ew")

        self.line_label = tk.Label(status_frame, text="Please select a line and press Start",
                                   font=self.label_font)
        self.line_label.pack(side="left", padx=10)

        self.status_label = tk.Label(status_frame, text="Welcome!",
                                     font=("Arial", 16, "bold"))
        self.status_label.pack(side="right", padx=10)

        # --- Initialize ---
        self.update_board_annotations()
        self.update_board_visuals()

    # --- Coordinate Mapping Functions (Same as before) ---

    def get_model_coords(self, view_r, view_c):
        if self.user_color == 'b':
            return 7 - view_r, 7 - view_c
        return view_r, view_c

    def get_view_coords(self, model_r, model_c):
        if self.user_color == 'b':
            return 7 - model_r, 7 - model_c
        return model_r, model_c

    # --- GUI Event Handlers ---

    def setup_menus(self):
        menubar = tk.Menu(self.root)
        openings_menu = tk.Menu(menubar, tearoff=0)

        def build_menu(parent_menu, data_dict):
            for key, value in data_dict.items():
                if isinstance(value, dict):
                    new_menu = tk.Menu(parent_menu, tearoff=0)
                    build_menu(new_menu, value)
                    parent_menu.add_cascade(label=key, menu=new_menu)
                elif isinstance(value, list):
                    parent_menu.add_command(
                        label=key,
                        command=lambda name=key, m=value: self.load_line(name, m)
                    )

        # This function now uses the *imported* OPENING_FAMILIES
        build_menu(openings_menu, OPENING_FAMILIES)
        menubar.add_cascade(label="Select Opening", menu=openings_menu)
        self.root.config(menu=menubar)

    def on_board_resize(self, event):
        min_dim = min(event.width, event.height)
        new_font_size = max(10, int((min_dim / 9) * 0.4))
        self.piece_font.config(size=new_font_size)

    def on_toggle_memorization_mode(self):
        if not self.memorization_mode.get() and self.is_user_turn():
            self.hint_view_coords = []
            self.update_board_visuals()
        elif self.memorization_mode.get() and self.is_user_turn():
            if self.is_practice_active:
                self.show_memorization_hint()
                self.update_board_visuals()

    # --- Core Logic Handlers ---

    def cancel_pending_move(self):
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    def load_line(self, name, moves):
        self.current_line_name = name
        self.current_line_moves = moves
        self.line_label.config(text=f"Loaded: {self.current_line_name}")
        self.start_practice()

    def set_color(self, selected_color):
        self.user_color = 'w' if "White" in selected_color else 'b'
        if self.is_practice_active:
            self.start_practice()
        else:
            self.update_board_annotations()
            self.update_board_visuals()

    def start_practice(self):
        self.cancel_pending_move()

        if not self.current_line_moves:
            self.status_label.config(text="Please select an opening from the menu!", fg="red")
            return

        self.board = copy.deepcopy(STARTING_BOARD)
        self.current_move_index = 0
        self.is_practice_active = True
        self.selected_square = None
        self.last_move_uci = None
        self.hint_view_coords = []
        self.line_label.config(text=f"Practicing: {self.current_line_name}")
        self.move_history_listbox.delete(0, tk.END)

        self.update_board_annotations()
        self.check_for_computer_move()
        self.update_board_visuals()

    def update_board_annotations(self):
        files = "abcdefgh"
        ranks = "87654321"

        if self.user_color == 'b':
            files = files[::-1]  # h-a
            ranks = ranks[::-1]  # 1-8

        for i in range(8):
            self.file_labels_top[i].config(text=files[i])
            self.file_labels_bottom[i].config(text=files[i])
            self.rank_labels_left[i].config(text=ranks[i])
            self.rank_labels_right[i].config(text=ranks[i])

    def update_board_visuals(self):
        last_move_view_coords = []
        if self.last_move_uci:
            try:
                (model_from_r, model_from_c), (model_to_r, model_to_c), _ = parse_move(self.last_move_uci)
                if model_from_r is not None:
                    view_from_r, view_from_c = self.get_view_coords(model_from_r, model_from_c)
                    view_to_r, view_to_c = self.get_view_coords(model_to_r, model_to_c)
                    last_move_view_coords = [(view_from_r, view_from_c), (view_to_r, view_to_c)]
            except Exception:
                pass

        for r in range(8):
            for c in range(8):
                model_r, model_c = self.get_model_coords(r, c)
                piece = self.board[model_r][model_c]

                self.board_squares[r][c].config(text=PIECE_SYMBOLS[piece])

                if (r, c) in self.hint_view_coords:
                    bg_color = "#90EE90"
                elif (r, c) in last_move_view_coords:
                    bg_color = "#FFFFE0"
                else:
                    bg_color = "#D2B48C" if (r + c) % 2 == 0 else "#8B4513"

                self.board_squares[r][c].config(bg=bg_color)

    def update_status_message(self):
        if not self.is_practice_active:
            self.status_label.config(text="Practice complete!", fg="blue")
            return

        if self.is_user_turn():
            turn_str = "White" if self.user_color == 'w' else "Black"
            self.status_label.config(text=f"Your turn ({turn_str}). Make your move.",
                                     fg="black")
            if self.memorization_mode.get():
                self.show_memorization_hint()
        else:
            self.status_label.config(text="Line is thinking...", fg="gray")
            if self.memorization_mode.get():
                self.hint_view_coords = []

    def on_square_click(self, r, c):
        if not self.is_practice_active or not self.is_user_turn():
            return

        if self.selected_square is None:
            model_r, model_c = self.get_model_coords(r, c)
            if self.board[model_r][model_c] == '.': return

            self.selected_square = (r, c)
            self.board_squares[r][c].config(relief=tk.SUNKEN, bg="#FFFF00")

        else:
            from_view_r, from_view_c = self.selected_square
            to_view_r, to_view_c = r, c

            self.selected_square = None

            if (from_view_r, from_view_c) == (to_view_r, to_view_c):
                self.update_board_visuals()
                return

            from_model_r, from_model_c = self.get_model_coords(from_view_r, from_view_c)
            to_model_r, to_model_c = self.get_model_coords(to_view_r, to_view_c)

            user_move_uci = self.coords_to_uci(from_model_r, from_model_c, to_model_r, to_model_c)
            target_move = self.current_line_moves[self.current_move_index]

            if self.is_promotion(user_move_uci, target_move):
                user_move_uci = target_move

            if user_move_uci == target_move:
                self.handle_correct_move(user_move_uci)
            else:
                self.handle_wrong_move()

    def handle_correct_move(self, uci_move):
        self.cancel_pending_move()
        self.hint_view_coords = []
        self.status_label.config(text=f"Correct! You played {uci_move}", fg="green")
        self.board = make_move(self.board, uci_move)
        self.last_move_uci = uci_move
        self.update_move_history_listbox(uci_move, self.current_move_index)
        self.current_move_index += 1

        if self.current_move_index >= len(self.current_line_moves):
            self.is_practice_active = False
            self.status_label.config(text="Congratulations! Line complete!", fg="blue")
            self.update_board_visuals()
            return

        self.update_board_visuals()
        self.after_id = self.root.after(750, self.check_for_computer_move)

    def handle_wrong_move(self):
        self.hint_view_coords = []
        self.status_label.config(text="WRONG! That is not the move in this line. Try again.",
                                 fg="red")
        self.update_board_visuals()

    def check_for_computer_move(self):
        self.after_id = None

        if not self.is_practice_active or self.is_user_turn():
            self.update_status_message()
            return

        target_move = self.current_line_moves[self.current_move_index]
        self.status_label.config(text=f"Line plays: {target_move}", fg="black")

        self.board = make_move(self.board, target_move)
        self.last_move_uci = target_move
        self.update_move_history_listbox(target_move, self.current_move_index)
        self.current_move_index += 1

        if self.current_move_index >= len(self.current_line_moves):
            self.is_practice_active = False
            self.status_label.config(text="Congratulations! Line complete!", fg="blue")
            self.update_board_visuals()
            return

        self.update_status_message()
        self.update_board_visuals()

        # --- Undo and Hint Logic ---

    def show_hint_button(self):
        if not self.is_practice_active or not self.is_user_turn():
            return

        target_move = self.current_line_moves[self.current_move_index]
        self.status_label.config(text=f"Hint: The correct move is {target_move}",
                                 fg="#0000FF")

        self.show_memorization_hint()
        self.update_board_visuals()

    def show_memorization_hint(self):
        if not self.is_practice_active or not self.is_user_turn():
            return

        target_move = self.current_line_moves[self.current_move_index]
        (model_from_r, model_from_c), (model_to_r, model_to_c), _ = parse_move(target_move)
        if model_from_r is None: return

        view_from_r, view_from_c = self.get_view_coords(model_from_r, model_from_c)
        view_to_r, view_to_c = self.get_view_coords(model_to_r, model_to_c)

        self.hint_view_coords = [(view_from_r, view_from_c), (view_to_r, view_to_c)]

    def undo_move(self):
        self.cancel_pending_move()

        if not self.is_practice_active or self.current_move_index == 0:
            return

        new_index = 0
        if not self.is_user_turn():
            new_index = max(0, self.current_move_index - 1)
        else:
            new_index = max(0, self.current_move_index - 2)

        self.current_move_index = new_index
        self.rebuild_board_from_index()

    def rebuild_board_from_index(self):
        self.board = copy.deepcopy(STARTING_BOARD)
        self.last_move_uci = None
        self.hint_view_coords = []

        for i in range(self.current_move_index):
            move_uci = self.current_line_moves[i]
            self.board = make_move(self.board, move_uci)
            self.last_move_uci = move_uci

        self.is_practice_active = True
        self.rebuild_move_history_listbox()
        self.update_board_annotations()

        self.check_for_computer_move()
        self.update_board_visuals()

    def rebuild_move_history_listbox(self):
        self.move_history_listbox.delete(0, tk.END)
        for i in range(self.current_move_index):
            move_uci = self.current_line_moves[i]
            self.update_move_history_listbox(move_uci, i)

    # --- Helper for Move History ---
    def update_move_history_listbox(self, uci_move, move_index):
        is_white_move = (move_index % 2 == 0)
        move_number = (move_index // 2) + 1

        if is_white_move:
            move_str = f"{move_number}. {uci_move}"
            self.move_history_listbox.insert(tk.END, move_str)
        else:
            last_index = self.move_history_listbox.size() - 1
            if last_index >= 0:
                last_line = self.move_history_listbox.get(last_index)
                new_line = f"{last_line} {uci_move}"
                self.move_history_listbox.delete(last_index)
                self.move_history_listbox.insert(tk.END, new_line)
            else:
                move_str = f"{move_number}. ... {uci_move}"
                self.move_history_listbox.insert(tk.END, move_str)

        self.move_history_listbox.see(tk.END)

    # --- Helper Methods ---
    def is_user_turn(self):
        if not self.is_practice_active: return False
        is_white_turn = (self.current_move_index % 2 == 0)
        return (is_white_turn and self.user_color == 'w') or \
            (not is_white_turn and self.user_color == 'b')

    def coords_to_uci(self, from_r, from_c, to_r, to_c):
        col_map = 'abcdefgh'
        row_map = '87654321'
        from_str = col_map[from_c] + row_map[from_r]
        to_str = col_map[to_c] + row_map[to_r]
        return from_str + to_str

    def is_promotion(self, user_move, target_move):
        return len(target_move) == 5 and user_move == target_move[:4]


# --- 6. Run the Application ---
if __name__ == "__main__":
    root = tk.Tk()
    app = ChessTrainerApp(root)
    root.mainloop()