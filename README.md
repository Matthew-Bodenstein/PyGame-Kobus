# PyGame-Kobus
# Kobus Level 1 — Die Dief (Pygame)

A small 2D Pygame project featuring a basic top-down character controller and an expanded game mode with moving enemies (“thieves”), collectible “ideas”, levels, a timer, and lives.

This repository contains **two builds**:
- **Build 1 (Q1)**: Base movement + background + music loop
- **Build 2 (Q2)**: Full game loop with collectibles, enemies, levels, HUD, win/lose states

---

## Features

### Build 1 (Q1) — Base Build
- Windowed game (800×600)
- Background image rendering
- Player sprite rendering
- Arrow-key movement (up/down/left/right)
- Background music looping

### Build 2 (Q2) — Expanded Game
- Player movement with **Arrow Keys or WASD**
- Moving enemy “thieves” that bounce around the screen
- Collectible “ideas” with a pulsing glow effect
- Level system with increasing difficulty
- Score targets per level
- Lives + timer system
- HUD display (Level, Score/Target, Lives, Time)
- Pause toggle (**P**)
- Music toggle (**M**)
- Restart on game over / win (**Enter**)

---

## Controls

**Build 1 (Q1)**
- Arrow Keys: Move player  
- Close window: Quit

**Build 2 (Q2)**
- Arrow Keys / WASD: Move player
- **P**: Pause / Resume
- **M**: Toggle music on/off
- **Enter**: Restart after Game Over / Win
- **Esc**: Quit

---

## Requirements
- Python 3.10+ recommended
- Pygame

Install dependencies:
```bash
pip install pygame

