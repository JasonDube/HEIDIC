# plant settings

**The land** · Built in CLIME (Dec 16 2026) - comes to LIME with the move

```
NAME.SETTING = value;
```

Set in `fn cell` (or `fn world`) for a plant named with `plant`. **cover** - the share of the land its stands cover, in percent (0: it doesn't grow). **apart** - no other plant closer, in feet. **slope** - never on ground steeper, in degrees (30). **below** - only below this share of the hills' height, in percent (100). **lean** - how much it leans with the slope, in percent (0). **size_min**, **size_max** - its size, in percent of the model's own (80, 120). **patch** - its stands are about this many feet across (80). **first** - who claims a spot first, the higher wins (100). **out_to** - drawn out to this far, in feet. **parts** - on: bends away from your feet. **seed** - another pattern of stands.

## Remarks

- cover is a real share: `cedar.cover = 20` puts cedar stands over a fifth of the land; slope, height and apart thin out what grows inside them.
- A misspelt setting is a red line listing the right ones: `cedar has no cvoer - it has cover, apart, ...`.

## Example

```
pink.cover = 91;
pink.slope = 35;
pink.out_to = 1000;
pink.parts = on;
cedar.first = 300;      // trees claim their spots before the flowers
```

## See also

[plant](plant.md) · [cell](cell.md) · [grass](grass.md)

---
[Contents](../00_contents.md)
