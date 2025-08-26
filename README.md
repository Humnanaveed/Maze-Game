# 🧩 Maze Game

**Maze Game** is a fun 2D maze navigation game built using **Processing**.  
The maze layout is loaded from a map file called `meow.txt`, which is then rendered into a colorful grid of walls, paths, treasures, and the exit.

Navigate through the maze using arrow keys, collect treasures, avoid bumping into walls, and reach the exit to win!

---

## 🎮 How to Play

- Use **arrow keys** to move:
  - `↑` Up
  - `↓` Down
  - `←` Left
  - `→` Right
- **Walls**: Hitting a wall deducts points.
- **Treasures**: Grant bonus points when collected.
- **Exit**: Reaching the exit ends the game.

---

## 🗺️ Map File: `meow.txt`

The map is stored in a plain text file named `meow.txt`, where each character represents a different tile type.

### Tile Legend:

| Symbol | Meaning           |
|--------|-------------------|
| `#`    | Wall              |
| `.`    | Empty path        |
| `T`    | Treasure          |
| `E`    | Exit (goal)       |
| `S`    | Player start pos  |

You can create or edit the `meow.txt` file to design your own maze. Just make sure the file stays in the same directory as your `.pde` sketch.

---

## How to Play
- Use the arrow keys (**Up, Down, Left, Right**) to move your character.  
- Avoid walls (you’ll lose points if you hit them).  
- Collect treasures (special colored boxes) to gain points.  
- Reach the exit to finish the game.  

## Features
- Customizable map using `meow.txt`.  
- Scoring system with penalties for walls and rewards for treasures.  
- A clear game-ending condition when reaching the exit.  

## Installation & Setup
1. Clone or download the repository.  
2. Open the project in Processing.  
3. Ensure `meow.txt` is in the correct folder so the game can load the maze.  
4. Run the sketch to start playing.  

## File Structure
- `MazeGame.pde` (main game code)  
- `meow.txt` (maze layout)  
- [Add any other relevant files here]

## Future Improvements (Optional)
List what you’d like to add later (e.g., more levels, timer, difficulty settings, sound effects).  

## Credits
- Developed by Humna.  
- Built using [Processing](https://processing.org/).

