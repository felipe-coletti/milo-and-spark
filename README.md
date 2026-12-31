# Milo & Spark

A side-scrolling platformer in Python and pygame. The prototype has the base it grows from: Milo moves and is animated from his sprite sheet.

## Running

```bash
pip install -r requirements.txt -r requirements-dev.txt
python main.py
python -m unittest
ruff check
ruff format --check
```

Arrow keys or `WASD` move Milo. `python main.py <seed>` opens the game of a seed; the window's title shows it. Nothing in the game is drawn at random yet, so for now every seed gives the same game.

## Structure

The project follows the basic game template of [conventions](https://github.com/felipe-coletti/conventions/tree/main/docs/folder-structure/game).

| Path | Holds |
| ---- | ----- |
| `src/world.py` | The rules, without pygame: `Character`, which walks and keeps the frame of its walk, and `World`, with Milo in it. The world advances by a fixed step, `STEP` in `src/settings.py`, however long a frame takes. |
| `src/game.py` | The window, the loop, the keys and the drawing. |
| `src/graphics/` | The sprite sheet reader and `CharacterSkin`, which cuts a character's frames for each direction. |
| `src/resources.py` | Where the assets are, also inside a built executable. |
| `src/settings.py` | The constants of the game. |
| `tests/` | Tests of the world and of the loop, run with no window. |
| `assets/images/` | The sprites of Milo and Spark and the background of the scene. |

## Releases

Publishing a release on GitHub builds the game for Windows, macOS and Linux and attaches a zip for each to it (`.github/workflows/release.yml`). Each zip holds the whole game in a single executable, made by PyInstaller, which builds only for the system it runs on; zipped, it keeps its permission to run on Linux and the links inside the app on macOS. The executables are not signed: Windows and macOS warn the first time one is opened. Only the Linux build has been run so far; the Windows and macOS builds and uploading the zips to itch.io or Steam have not been tried. To build one for the system you are on:

```bash
pip install -r requirements.txt -r requirements-build.txt
python scripts/build.py <version>
```

## License

The code is under the MIT License. See [LICENSE](LICENSE). The art in `assets/` is not covered by it.
