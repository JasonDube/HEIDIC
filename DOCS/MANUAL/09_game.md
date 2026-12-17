# HEIDIC Manual, Part 9: The game, main and include

[Contents and glossary: every word, with an example](00_contents.md) · [Part 1: Actions and wait](01_wait.md) · [Part 2: Declarations](02_declarations.md) · [Part 3: Events and you](03_events.md) · [Part 4: Keys, the mouse and the player](04_keys.md) · [Part 5: Sound](05_sound.md) · [Part 6: Animation](06_animation.md) · [Part 7: Physics](07_physics.md) · [Part 8: Bots, skills and the simulation](08_bots.md) · [Part 10: The land](10_land.md)

> Status (Dec 14 2026): built. Everything in this chapter works in LIME. The demo is HeidicDemo itself: its `game.json`, its `main.hd`, and the **game** page of the Node Graph.

Parts 1 to 8 were about what goes *inside* a script. This part is about how a whole game holds together:

- **The game file** (`game.json`) says what the game is: its name, its main script, its worlds and their cells.
- **main** belongs to the game, not to any cell. It's the one place the game starts.
- **include** is how main says which scripts the game uses, like `#include` in C. A script nobody includes doesn't count.
- **The game page** in the Node Graph draws all of it as a map, with "you are here" on the cell you have open.

---

## 1. The ladder: model, asset, cell, world, game

Every LIME project is a folder. What's in it decides what it is:

| | What it is | Example |
|---|---|---|
| **model** | one mesh | a sword, a rock |
| **asset** | something ready to place: a model with its materials, maybe a body or a script | a guard, a lamp post |
| **cell** | a place: assets placed on the ground, a `.cell` file in `cells/` | the gun range, the field |
| **world** | a group of cells that belong together | the lessons, a kingdom |
| **game** | worlds, plus the one main script that runs them | HeidicDemo |

A folder with a `game.json` in it is a **game**. A folder with only a `lime.project` is something smaller: a model, an asset, a few cells. Those still work exactly as before (section 5).

---

## 2. The game file: game.json

HeidicDemo's:

```json
{
  "name": "HeidicDemo",
  "main": "main.hd",
  "start": "lessons/demo",
  "worlds": [
    { "name": "lessons", "cells": ["demo", "gun", "coins", "pickup", "turret", "enemy", "physics", "field"] }
  ]
}
```

- **`main`:** the game's main script, a file in the game folder.
- **`start`:** the **root** cell, where the game begins, written `world/cell`. (Windows > Games > Open opens it.)
- **`worlds`:** each world's cells, by name (their files are in `cells/`). A small game has one world.
- **Cells can hold cells.** Write `{ "name": "town", "cells": ["inn", "smithy"] }` in place of a plain name and the inn and smithy sit inside the town.

You seldom need to write this file by hand: the game page writes it for you (section 4). Any other lines in it (credits, a description) are kept as they are.

---

## 3. main and include

`main.hd` is the game's script. At the top, it **includes** every other script the game uses:

```
// main.hd - HeidicDemo
include "characters.hd";    // target_guard, friendly - a shared library
include "lifts.hd";         // lift - a shared library
include "gun.hd";           // the lessons' own scripts, in scripts/
include "coins.hd";
include "field.hd";

var score = 0;              // globals: the whole game sees them

fn main(): void {
    load_cell("demo");      // the game begins in the demo cell
}
```

### The three rules

1. **Only what's included counts.** A script nobody includes does nothing in this game. Give an object an action from a file that isn't included and LIME says so in red (in Attributes > Action, and when you press F8), with the line to add:

   ```
   Lift: there's no action called lift in the game's scripts - it's in lifts.hd, which isn't included: add  include "lifts.hd";  to main.hd
   ```

   (This also tells the finished game which files to pack.)

2. **Shared libraries.** A script written once can be used by every game. `include "lifts.hd";` looks in four places, in this order:

   1. beside the file that includes it,
   2. the game's `scripts/` folder,
   3. the game's own folder,
   4. the **shared library**, `~/Documents/HEIDIC/lib`.

   The first one found wins, so a game's own `lifts.hd` beats the shared one, the same as C's local headers.

3. **Libraries can include libraries.** `characters.hd` can include `walking.hd`. A file included twice is read once.

A misspelt name is a red line, naming everywhere it looked:

```
include "lift.hd" - there's no lift.hd beside it, in the game's scripts/ or folder, or in ~/Documents/HEIDIC/lib
```

### A cell's script nodes

A script wired to objects with a **script node** in the Node Graph (Part 1) counts as that cell including it. You don't have to add it to main as well. It counts only while that cell is open. (Each HeidicDemo lesson has one for its own script: the gun cell's `gun` node is `gun.hd`.)

### The cell's own script

A script node in the cell that **isn't wired to any object** is the cell's own. Its `fn cell` says what grows on the cell's land and how, its grass, wind and clouds; `main.hd` names the plants (`plant cedar = "cedar.glb";`) and its `fn world` says what's the same in every cell. All of that is [Part 10](10_land.md).

### F8 in any cell

Press F8 in any cell of the game and **main runs first**: its includes, its globals, then `fn main()`. Then the open cell plays. Its `load_cell("demo")` does nothing when a cell is already open (Part 1, [load_cell](reference/load_cell.md)), so every lesson can still be tried on its own.

---

## 4. The game page

Open the **Node Graph** and pick **game** from the page list (beside scene, body, brain and motion). It draws the game as a tree:

```
GAME  HeidicDemo
  script  main.hd              main script
    script  characters.hd      shared library
    script  lifts.hd           shared library
    script  gun.hd             included
    ...
  world  lessons
    cell  demo     15 objects  -  root            (gold)
    cell  gun      18 objects  -  you are here    (green)
    cell  coins    16 objects
    ...
script  old_test.hd            not included       (grey)
```

- **It's a map.** It shows where you are in the game: the cell you have open is green, **you are here**. The root cell, where the game begins, is gold. It doesn't jump you to another cell. Open cells the usual way (File > Open).
- **Scripts** hang under the one that includes them. A script in the game's folder that nobody includes sits apart at the bottom, greyed. (A shared library nobody includes isn't shown: it isn't part of this game.)
- **The mouse wheel zooms**, from the whole game in a corner up to big words. Zoomed out, each box is one line, except "you are here" and "root".
- **Right-click to change the game.** Each change writes `game.json` straight away:

| Right-click on | Choices |
|---|---|
| the game | Add a world |
| a world | Add a cell, Rename..., Remove the world (its cells stay in cells/) |
| a cell | Make it the root cell (where the game begins), Add a cell inside it, Take it out of the game (the file stays) |
| a cell in no world (greyed, at the bottom) | Put it in a world |

- **A project with no game.json:** the page has a **Make ... a game** button. It writes one, with every cell in `cells/` in one world and the open cell as the root.

---

## 5. Projects that aren't games

A project with only a `lime.project` (no `game.json`) works as it always did. **Every** `.hd` file in the project folder and its `scripts/` folder is read, as one script; there's no need for `include`. `include` lines in one are fine, too: they're read as usual.

Skills (`skills/*.hd`, Part 8) are the same either way: every bot can use every skill in the folder.

---

## 6. Try it

1. Open HeidicDemo's gun lesson (`cells/gun.cell`). Open the Node Graph and pick **game**. The gun cell is green, *you are here*; demo is gold, *root*.
2. Turn the mouse wheel down until the whole game fits, then back up.
3. In `main.hd`, put `//` in front of `include "lifts.hd";` and save it (Ctrl+S in the Code window). On the game page, `lifts.hd` is gone from under main. Press F8: the lift doesn't move, and a red line says `lifts.hd` isn't included, with the line to add. Take the `//` away and save. The lift works again.
4. Write `include "lift.hd";` (no s) and save: a red line says where it looked. Put the s back.
5. Press F8 in the gun cell. main runs, then the gun lesson plays as before.

---

## Words in this part

| Word | Written | What it means |
|---|---|---|
| [**include**](reference/include.md) | `include "FILE.hd";` | Makes another script part of the game. |
| [**game.json**](reference/game_json.md) | `game.json` | The game file: name, main script, root cell, worlds and cells. |
| [**shared library**](reference/shared_library.md) | `~/Documents/HEIDIC/lib` | Scripts every game can include. |
| [**game page**](reference/game_page.md) | `Node Graph > game` | The game drawn as a map, with you are here. |
| [**main**](reference/main.md) | `fn main(): void { ... }` | Where the game starts: now it belongs to the game. |
| [**main.hd**](reference/main_hd.md) | `main.hd` | The game's main script, named in game.json. |
