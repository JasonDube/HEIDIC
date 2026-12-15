# game.json

**The game** · Built (step 1, Dec 13 2026)

```
game.json
```

A folder with a game.json is a game. It names the game's main script, its **root** cell (where the game begins) and its worlds, each with its cells (files in `cells/`). A cell can hold cells. The game page writes it for you; any other lines in it are kept.

## Remarks

- **start** is the root cell, written world/cell. Windows > Games > Open opens it.
- A folder with only `lime.project` is a project, not a game: a model, an asset, a few cells.
- Older games have a module.json instead; LIME still reads it.

## Example

```
{
  "name": "HeidicDemo",
  "main": "main.hd",
  "start": "lessons/demo",
  "worlds": [
    { "name": "lessons", "cells": ["demo", "gun", { "name": "town", "cells": ["inn"] }] }
  ]
}
```

## See also

[main.hd](main_hd.md) · [include](include.md) · [game page](game_page.md)

---
[Contents](../00_contents.md)
