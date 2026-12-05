# Asteroids (pygame)
A 2D arcade space shooter inspired by the classic Asteroids game, built with Python and Pygame.

<img width="1480" height="895" alt="asteroids_screenshot" src="https://github.com/user-attachments/assets/253529a4-ff78-45ba-ae54-78264ba5f13b" />

## Overview
This project was built to practice and showcase object-oriented programming (OOP), game loop architecture, 2D vector mathematics and collision detection using Pygame.

## Features
- **Player Controls:** Smooth ship rotation, forward thrust and projectile firing.
- **Dynamic Asteroid Field:** Asteroids spawn randomly along screen edges and split into smaller fragments upon destruction.
- **Collision Detection:** Radius-based collision handling between bullets, asteroids and the player ship.
- **Game Loop Architecture:** Managed delta-time updates for consistent movement speed across different frame rates.
- **Scoring:** Simple counter that increases by 10 per asteroid shot.

## Tech Stack
- **Language:** Python 3.10+
- **Library:** Pygame

## Installation & Setup
1. **Clone the repository:**
   ```bash
   git clone https://github.com/YoshanR/Asteroids.git
   cd Asteroids

2. **Create and activate a virtual environment** (optional)
   ```bash
   python3 -m venv venv
   For Linux:
   source venv/bin/activate
   For Windows:
   venv\Scripts\activate
   
3. **Install dependencies**
   ```bash
   pip install pygame
   
4. **Run the game**
   ```bash
   python3 main.py

## Controls
- Up Arrow __________ Move forward
- Left Arrow _________ Rotate left
- Right Arrow ________ Rotate right
- Down Arrow _______ Move backwards
- Space ______________ Fire laser

## Architecture and Design Decisions
- **Inheritance & Hierarchy:** Utilized a base CircleShape class to standardize position, velocity and collision logic across Player, Asteroid, and Shot objects.

- **Sprite Groups:** Leveraged Pygame sprite groups to decouple object rendering (drawable) from simulation state (updatable).

- **Frame-rate Independence:** Scaled physics calculations using delta time (dt) inside the main loop to ensure consistent game speed regardless of hardware performance.

## Future Improvements
- Add pixel art for ship, asteroids and lasers
- Particle effects for destroying asteroids
- Screen wrap around mechanics
- Handle collision between asteroids
   
