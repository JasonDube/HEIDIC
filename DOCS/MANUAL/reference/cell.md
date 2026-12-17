# cell

**The land** · Built in CLIME (Dec 16 2026) - comes to LIME with the move

```
fn cell(): void { ... }
```

A plain function in the cell's **own script** - the script node in its Node Graph that isn't wired to any object (Part 8). It runs when the cell opens, after the game's `fn world`, and again every time you save, so the field changes in front of you. A mistake turns the node red and the cell keeps what it had. The Vegetation panel writes its changes in here too: the script is the one true record.

## Remarks

- A cell with no script yet: the first change in the Vegetation panel makes one, a script node named after the cell.
- Double-click the node (scene page) or the script on the game page to open it.
- `wait`, objects, keys, sounds and the player give a red line: fn cell runs as the cell opens, before anything moves.

## Example

```
fn cell(): void {
    cedar.cover = 8;
    cedar.apart = 16;
    grass.cover = 30;
    clouds.on = on;
}
```

## See also

[world](world.md) · [plant settings](plant_settings.md) · [grass](grass.md) · [wind](wind.md) · [clouds](clouds.md) · [script node](script_node.md)

---
[Contents](../00_contents.md)
