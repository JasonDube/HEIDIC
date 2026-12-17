# main

**Program structure** · Built (step 1, Dec 13 2026)

```
fn main(): void { ... }
```

The function every game starts with. It belongs to the game, not to any cell: it's in the game's main script (`main.hd`, named in game.json). Nitro runs it once, when you press F8 in any cell of the game (and, later, when someone starts the finished game). It runs before any object's action starts. `main` belongs to no object, so it has no `my`.

## Remarks

- A project has one `main`. Two files that both have one is a mistake, shown in red.
- F8 in any cell runs main first, then the open cell plays. `load_cell` does nothing when a cell is already open, so each cell can still be tried on its own.
- `main` can `wait` like any other function: it's a task too.
- Using `my` inside `main` stops it with a red line: main belongs to no object.
- A project with no `main` still plays: every object's action starts anyway.
- The game's plants are named at the top of main.hd (`plant cedar = "cedar.glb";`), and its `fn world` holds what's the same in every cell (Part 10).

## Example

```
fn main(): void {
    print("the game begins");
    load_cell("damage");    // opens <project>/cells/damage.cell
}
```

## See also

[fn](fn.md) · [action](action.md) · [load_cell](load_cell.md) · [main.hd](main_hd.md) · [include](include.md) · [game.json](game_json.md)

---
[Contents](../00_contents.md)
