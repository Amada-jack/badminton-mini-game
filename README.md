# Shuttle Rally

A beginner-friendly Python badminton-inspired arcade game. Keep the shuttle in play using a movable racket and try to beat your rally score.

## Getting started

Requires Python 3.9+ with Tkinter. No pip packages are required. On Linux, Tkinter may need to be installed separately (for example `python3-tk` on Ubuntu).

```bash
python game.py
```

## Controls

- Left/right arrows or A/D: move the racket
- Space: pause/resume
- R: restart

Each successful return earns one point and gradually increases the rebound speed. Three missed returns end the game. The **BEST** counter shows your highest rally score since opening the game. It survives a restart with R and resets when you close the window.

## Testing

```bash
python -m unittest -v
```

The game logic is separated from the Tkinter interface so collision detection, scoring, boundaries and game-over behavior can be tested without a graphical display.

## Project structure

- `game.py`: game state, physics and UI
- `test_game.py`: automated unit tests
- `LICENSE`: MIT license

## Contributing

Bug reports, gameplay ideas and improvements are welcome. Please run the tests before submitting changes. This is an introductory learning project, not a realistic badminton simulation.
