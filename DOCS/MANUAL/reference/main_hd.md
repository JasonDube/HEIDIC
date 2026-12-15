# main.hd

**Program structure** · Built (step 1, Dec 13 2026)

```
main.hd
```

The game's main script: `fn main()`, the game's globals, and an `include` line for every other script the game uses. In a **game** (a folder with game.json), Nitro reads main.hd, the files it includes, and the open cell's script nodes - nothing else. In a project that isn't a game (only `lime.project`), Nitro reads `main.hd` and every other `.hd` file in the folder and its `scripts/` folder, as one script. (Files in `skills/` are crowd skills, not game script.)

## Remarks

- No scripts yet? Attributes > Action has a **Make main.hd** button. It writes a starter file and opens it.
- Attributes > Action > **Edit** opens the script holding the chosen action in Windows > Code.
- Saving a script is enough: LIME reads it again within half a second, even during Play.
- game.json can name another file as main (`"main": "game.hd"`). If that file isn't there, a red line says so.

## Example

```
my_game/
    game.json         <- "main": "main.hd"
    main.hd           <- include lines, globals, fn main()
    scripts/
        enemies.hd    <- included by main.hd
    cells/
        damage.cell
```

## See also

[main](main.md) · [action](action.md) · [include](include.md) · [game.json](game_json.md)

---
[Contents](../00_contents.md)
