# model

**Declarations** · Planned (not built yet)

```
model NAME = "file.glb";
```

Declares a model the script creates during play (bullets, effects). Only the file name: Nitro finds it in the project's `models/` folder (or the project folder). Loaded before Play starts, and it's on the finished game's packing list.

## Remarks

- A missing file is a red line naming it; the game still runs.

## Example

```
model shot = "shot.glb";
```

## See also

[var](var.md)

---
[Contents](../00_contents.md)
