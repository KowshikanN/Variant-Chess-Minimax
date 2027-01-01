# Variant Chess Engine & Minimax AI in Pygame-CE

A Pygame-CE desktop UI and game loop built on top of a custom chess-variant engine and **Minimax** AI originally created for an **Intro to Intelligent Systems** assignment at the **University of Guelph (UofG)**.

In the original coursework, the engine and search logic focused on board-state generation and evaluation. This continuation wraps that engine in an interactive Pygame-CE interface so you can select pieces, preview legal moves and firing squares, play **White** against the **Black** Minimax AI, trigger game-over states, and restart matches.

---

## Rules & Win Condition

* **Sides:** The **player is White (`w`)** and the **AI is Black (`b`)**.
* **Win Condition:** Capturing the opponent's **King** wins the game. If Black's King is removed, the player wins; if White's King is removed, the AI wins.
* **Contagion Mechanic:** Active **Zombies** of the current turn's color infect orthogonally adjacent enemy pieces (up, down, left, right), converting them into Zombies of that color—except **Kings** and other **Zombies** are immune.
* **Turn Flow:** Clicking a friendly piece highlights valid destinations (or firing squares for the Canon). Committing a move applies contagion (when not already applied), flips the turn, checks for King capture, and lets the AI respond.

### Piece Movement & Abilities

| Piece | Symbol | Behavior (from `edges.py`) |
| :--- | :---: | :--- |
| **Peon** | `P` | Moves 1 square forward (White `+y`, Black `-y`) and captures diagonally forward. Promotes to a **Zombie** upon reaching the back rank (`y=7` for White, `y=0` for Black). |
| **Rook** | `R` | Slides any number of unobstructed squares orthogonally; stops on or after capturing an enemy. |
| **Bishop** | `B` | Slides any number of unobstructed squares diagonally; stops on or after capturing an enemy. |
| **Queen** | `Q` | Slides any number of unobstructed squares orthogonally or diagonally. |
| **Knight** | `N` | Jumps in an L-shape (`±2, ±1` / `±1, ±2`), ignoring intervening pieces, and can capture enemies on the landing square. |
| **King** | `K` | Moves 1 square in any of the 8 directions and can capture enemies; losing it ends the game. |
| **Zombie** | `Z` | Moves 1 square orthogonally and can capture enemies; participates in the **Contagion** conversion rule. |
| **Canon** | `C` | Moves 1 square orthogonally into empty squares (cannot capture by stepping) **or** fires along diagonal rays to clear occupied squares on those diagonals. |
| **Catapult** | `F` | Moves 1 square in any of the 8 directions into empty squares (cannot capture by stepping) and can **sling** an adjacent friendly piece along the opposite ray (including promoting a `Peon` landing on the back rank to a `Zombie`). |

---

## How the AI Works (`algo.py`)

The opponent is powered by `MinimaxAI` using **Minimax with Alpha-Beta Pruning**:

1. **Depth & Terminal Check:** Recurses up to `max_depth` (default `5` in `algo.py`, configurable in `GameState`, e.g., `ai_depth=2` for snappier GUI turns) or stops early if `board.next()` has no legal successors.
2. **Heuristic Evaluation:** Leaf boards are scored by summing three modules under `huristics/`:
   * `king_survival(board)` — rewards King preservation / penalizes King loss for win/loss evaluation.
   * `zombie_amt(board)` — rewards board states with more friendly Zombies.
   * `attack_defend(board)` — evaluates material/positional balance for offense and defense.
3. **Alpha-Beta Pruning:** Tracks `alpha` (best guaranteed score for the maximizing side) and `beta` (best guaranteed score for the minimizing side), breaking out of branches when `beta <= alpha` to cut unnecessary search states.
4. **Move Selection:** Iterates candidate `Board` states from `board.next()` and returns `(score, best_move)` to `GameState.make_ai_move()`.

---

## Tech Stack

* **Language:** Python 3
* **GUI & Rendering:** [Pygame-CE](https://pyga.me/docs/) (`pygame-ce`)
* **Game Engine:** Custom `Board` and `Piece` hierarchy (`edges.py`)
* **Search / AI:** Minimax with Alpha-Beta pruning + modular heuristics (`algo.py`, `huristics/`)
* **Sprites:** 2D chess/variant PNG assets loaded from `./assets/`

---

## Project Structure (Typical Layout)

```text
.
├── main.py                  # Pygame-CE entry point, event loop, click-to-board mapping
├── edges.py                 # Board, Contagion, and Piece move/action generators
├── algo.py                  # MinimaxAI with alpha-beta pruning
├── huristics/
│   ├── king_survival.py
│   ├── zombie_amt.py
│   └── attack_defend.py
├── gui/
│   ├── settings.py          # Window size, colors, tile dimensions, offsets
│   ├── game_state.py        # Turn state, move matching, AI turn trigger, win/reset logic
│   └── renderer.py          # Board, sprite, highlight, and game-over overlay rendering
└── assets/                  # Piece sprites (e.g., wK.png, bZ.png, wC.png, wF.png)
```

## How to Run Locally

### 1. Prerequisites
* **Python 3** installed on your system.
* **Git** (or download the repository as a ZIP).

### 2. Clone & Set Up a Virtual Environment
```bash
git clone ...
cd ...

# Create a virtual environment
python -m venv .venv

# Activate it
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install pygame-ce
```

### 4. Verify Project Files & Assets
Make sure you run the game from the **repository root** and that the following are in place:
* Core scripts: `main.py`, `edges.py`, `algo.py`
* Heuristics folder: `huristics/` (`king_survival.py`, `zombie_amt.py`, `attack_defend.py`)
* GUI folder: `gui/` (`settings.py`, `game_state.py`, `renderer.py`)
* Sprites folder: `assets/` containing the piece PNGs (e.g., `wK.png`, `bZ.png`, `wC.png`, `wF.png`), since `load_chess_sprites()` loads relative to `./assets/`.

### 5. Launch the Game
```bash
python main.py
```

### Controls
* **Left-click a White piece:** Select it and highlight legal moves or Canon firing squares.
* **Left-click a highlighted square:** Commit the move or action.
* **Left-click `Restart` (on game over) or press `R`:** Reset the board and start a new match.

### Notes
* Higher `ai_depth` values run Minimax synchronously on the main thread and may briefly pause the window while the AI calculates its move (`ai_depth=2` is recommended for smooth play).
* To run the standalone CLI move-generator from the original assignment instead of the Pygame UI:
  ```bash
  python edges.py < board.txt
  ```

## Credits & References

* **Course Origin:** Continuation of an **Intro to Intelligent Systems** project at the **University of Guelph (UofG)**.
* **Piece Assets:** [ChessCraft Creative Commons](https://gitlab.com/zulban/chesscraft-creative-commons) — source for all chess and custom variant piece sprites.
* **Framework & Learning Resource:** [Pygame-CE Docs](https://pyga.me/docs/) — official documentation used to learn Pygame-CE and build the game UI.

## TODO: Future Upgrades

### 1. Menus & Flow
-  **Main menu screen** (`Start Game`, `Settings`, `How to Play`, `Quit`) before jumping straight into the board.
-  **Pause / top HUD bar** showing current turn (`White` / `Black`), AI search depth, move counter, and a quick `Restart` / `Menu` button.
-  **Game-mode options** (e.g., `Player vs AI` as default, plus `2-Player Local` by setting `ai_color=None` or `AI vs AI` for testing heuristics).

### 2. Settings & Customization
-  **In-game settings screen** (persisted to a small JSON/config file so changes survive restarts):
    - AI search depth (`1`–`4`, with a warning that higher depths block the UI thread).
    - Board theme / colors (`DARK_SQUARE`, `LIGHT_SQUARE`, highlight colors).
    - Audio toggles (move, capture, contagion, and game-over sound effects).
    - Optional board coordinates (`a–h`, `1–8`) and last-move highlights.

### 3. AI & Responsiveness
-  **Background AI worker thread** so Minimax doesn't freeze the Pygame window while thinking.
-  **Thinking indicator** (`"AI is thinking..."`) and input locking during calculation.

### 4. Gameplay & Engine Edge Cases
-  **Audit `Catapult` sling-captures** in `edges.py` to confirm whether capturing via sling should leave the flung piece on the landing square or clear it.
-  **Draw / stalemate / no-legal-moves handling** in `check_game_over()` so games can't get stuck if a side has no moves left.

### 5. Quality-of-Life & Repo Polish
-  **Move history & capture log** panel alongside the board.
-  **Undo / replay support** for debugging AI blunders.
-  **Automated tests** (`pytest`) for King-capture win detection, `Canon` firing, `Catapult` slinging, and `Board.from_string()` parsing.