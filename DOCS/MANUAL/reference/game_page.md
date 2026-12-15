# game page

**The game** · Built (step 1, Dec 13 2026)

```
Node Graph > game
```

The Node Graph's **game** page draws the open cell's game as a tree: the game, main.hd with the scripts it includes under it, then each world and its cells. The cell you have open is green, **you are here**; the root cell is gold, **root**. A script in the game folder that nobody includes sits apart at the bottom, greyed. It's a map: it doesn't open other cells.

## Remarks

- The mouse wheel zooms. Zoomed out, each box is one line, except you are here and root.
- Right-click the game: Add a world. A world: Add a cell, Rename..., Remove the world. A cell: Make it the root cell, Add a cell inside it, Take it out of the game.
- A cell in cells/ that's in no world is shown apart, greyed: right-click > Put it in a world.
- A project that isn't a game yet: the page has a Make ... a game button. It writes game.json with every cell in one world.

## Example

```
GAME  HeidicDemo
  script  main.hd            main script
    script  lifts.hd         shared library
    script  gun.hd           included
  world  lessons
    cell  demo     - root
    cell  gun      - you are here
```

## See also

[game.json](game_json.md) · [include](include.md) · [script node](script_node.md)

---
[Contents](../00_contents.md)
