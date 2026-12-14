# model

**Declarations** · Built (step 1, Dec 13 2026)

```
model NAME = "file.glb";
```

Declares a model the script creates during play (bullets, effects). Only the file name: Nitro finds it in the project's `models/` folder (or the project folder). It's on the finished game's packing list. (Built now: found by name and checked. Loading it and using it come with the words that need it: playing sounds, drawing pictures, `create`.)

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
