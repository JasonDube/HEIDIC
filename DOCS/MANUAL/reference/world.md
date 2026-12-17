# world

**The land** · Built in CLIME (Dec 16 2026) - comes to LIME with the move

```
fn world(): void { ... }
```

A plain function in `main.hd` for what's the same in every cell of the game - a default wind, say. It runs when a cell opens and whenever a script is saved, before the cell's own `fn cell`, which then says what's different there. Settings, variables, `if`, `while` and maths work; `wait`, objects, keys, sounds and the player don't (they belong to actions and `fn main`).

## Remarks

- Optional: a game with no `fn world` just runs each cell's `fn cell`.

## Example

```
fn world(): void {
    wind.strength = 40;     // a breeze everywhere, unless a cell says otherwise
}
```

## See also

[cell](cell.md) · [main](main.md) · [wind](wind.md)

---
[Contents](../00_contents.md)
