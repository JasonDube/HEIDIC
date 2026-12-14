# sound

**Declarations** · Planned (not built yet)

```
sound NAME = "file.wav";
```

Declares a sound the game uses. Only the file name: Nitro finds it in the project's `sounds/` folder (or the project folder). Loaded before Play starts, and it's on the finished game's packing list.

## Remarks

- A missing file is a red line naming it; the game still runs.

## Example

```
sound shot = "shot.wav";
```

## See also

[var](var.md)

---
[Contents](../00_contents.md)
