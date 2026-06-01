# Eco-Vacuum Challenge

Welcome to the **Eco-Vacuum Challenge**, a top-down, strategy-driven, eco-friendly learning game built using Vanilla HTML, CSS, and Javascript. 

Players operate a smart robotic vacuum cleaner to clean rooms and public spaces while balancing battery consumption, waste capacity, and correct recycling practices.

## Features

- **2D Game Grid**: Navigate through multiple levels (Cozy Living Room, Sunny Kitchen, Recycling Plaza, High-Tech Eco Lab) with custom layouts and obstacle designs.
- **Dual Control Modes**:
  - **Manual Keyboard**: Steer the vacuum using Arrow keys or `WASD`.
  - **AI Autonomous**: Sit back and watch the vacuum solve pathfinding challenges automatically using A* search.
- **AI Brain Tuning**: Adjust sliders for **Battery Conservation**, **Suction Priority**, and **Sorting Urgency** to modify the robot's target optimization formula in real-time.
- **Search Frontier Visualization**: Enable "Show AI Thinking" to see glowing, semi-transparent overlays showing the nodes evaluated by the A* pathfinding search tree.
- **Recycling Depot**: Unload and sort plastic, organic, paper, electronic, and hazardous waste into correct bins for score boosts.
- **Smart Recycling Quiz**: Pop-up quiz cards test sustainability habits (such as correct disposal of soft plastics or energy saved by recycling aluminum cans).
- **Upgrade Shop**: Purchase solar panels (for passive battery recharging in light zones), larger batteries, efficient motors, larger holding tanks, and hazardous material containment shields.
- **Web Audio Synthesis**: Fully synthesized sound effects using the browser's HTML5 Web Audio API (no external file dependencies).

## Installation and Running

1. Simply clone or copy the project files to your local drive.
2. Locate and open the [index.html](file:///c:/Users/Aneesh/.vscode/eco-vacuum-challenge/index.html) file directly in any modern web browser (Chrome, Firefox, Edge, Safari, Brave). No compilation or Node installation is required!
3. Alternatively, run a local development server in the directory:
   ```bash
   npx http-server ./
   ```

## File Structure

- `index.html` - Game structure, sliders, dials, panels, and dashboard widgets.
- `style.css` - Custom styling using dark mode aesthetics, glassmorphism, responsive grids, and CSS animations.
- `audio.js` - Web Audio API synthesizer generating real-time retro sound effects.
- `ai.js` - Pathfinding logic containing grid-based A* Search and target selection heuristics.
- `game.js` - Main game engine handling states, particle physics, level designs, canvas drawings, and game events.
- `ai.py` - Python port of the AI controller, pathfinding, and decision heuristics.
- `game.py` - Python game engine port including levels, state handling, and rendering logic.
- `main.py` - Python entry point for running the game with Pygame.

## Python Port

A Python version of the Eco-Vacuum Challenge has been added in `ai.py`, `game.py`, and `main.py`.
To run it, install Pygame and launch the entry point:

```bash
pip install pygame
python main.py
```
