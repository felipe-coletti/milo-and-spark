# Milo & Spark

A side-scrolling platformer in Python and pygame. The prototype has the base it grows from: Milo moves and is animated from his sprite sheet.

## Running

```bash
pip install pygame-ce
python main.py
```

Arrow keys or `WASD` move Milo.

## Structure

| Folder | Holds |
| ------ | ----- |
| `entities/` | `Character`, which moves and animates a skin, and `Player`, the character the keyboard controls. |
| `graphics/` | The sprite sheet reader and `CharacterSkin`, which cuts a character's frames for each direction. |
| `assets/images/` | The sprites of Milo and Spark and the background of the scene. |

## License

The code is under the MIT License. See [LICENSE](LICENSE). The art in `assets/` is not covered by it.
