# image

**Declarations** · Planned (not built yet)

```
image NAME = "file.png";
```

Declares a picture the game uses (crosshair, panel, icon). Only the file name: Nitro finds it in the project's `images/` folder (or the project folder). Loaded before Play starts, and it's on the finished game's packing list.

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
