# plant

**The land** · Built in CLIME (Dec 16 2026) - comes to LIME with the move

```
plant NAME = "FILE.glb";
```

Ties a word to a plant model, so every cell's script can say how it grows: `cedar.cover = 8;`. Write it once, at the top of the game's `main.hd`. Naming a plant grows nothing - a plant grows only in a cell whose script gives it a `cover` above 0. The file is looked for in the game's `models/` folder, then the game folder, then LIME's own plants (`assets/plants`).

## Remarks

- A file that can't be found is a red line naming it.
- Every plant named here is listed in the Vegetation panel, with a box: grows in this cell or not.

## Example

```
plant cedar  = "cedar.glb";
plant privet = "bush_privet_01.glb";
plant pink   = "grass_flower_pink.glb";
```

## See also

[plant settings](plant_settings.md) · [cell](cell.md) · [main.hd](main_hd.md)

---
[Contents](../00_contents.md)
