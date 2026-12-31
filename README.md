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

## Releases

Publishing a release on GitHub builds the game for Windows, macOS and Linux and attaches a zip for each to it (`.github/workflows/release.yml`). Each zip holds the whole game in a single executable, made by PyInstaller, which builds only for the system it runs on; zipped, it keeps its permission to run on Linux and the links inside the app on macOS. The executables are not signed: Windows and macOS warn the first time one is opened. Only the Linux build has been run so far; the Windows and macOS builds and uploading the zips to itch.io or Steam have not been tried. To build one for the system you are on:

```bash
pip install pygame-ce
pip install -r requirements-build.txt
python scripts/build.py <version>
```

## License

The code is under the MIT License. See [LICENSE](LICENSE). The art in `assets/` is not covered by it.
