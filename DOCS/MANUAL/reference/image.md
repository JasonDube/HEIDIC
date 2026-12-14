# image

**Declarations** · Built (step 1, Dec 13 2026)

```
image NAME = "file.png";
```

Declares a picture the game uses (crosshair, panel, icon). Only the file name: Nitro finds it in the project's `images/` folder (or the project folder). It's on the finished game's packing list. (Built now: found by name and checked. Loading it and using it come with the words that need it: playing sounds, drawing pictures, `create`.)

## Remarks

- A missing file is a red line naming it; the game still runs.

## Example

```
image crosshair = "crosshair.png";
```

## See also

[var](var.md)

---
[Contents](../00_contents.md)
