# grass

**The land** · Built in CLIME (Dec 16 2026) - comes to LIME with the move

```
grass.SETTING = value;
```

**cover** - the share of the land with grass, in percent (0: none). **patch** - patches about this many feet across (92). **fade** - each patch thins out over its last few feet (6). **low**, **high** - the shortest and tallest blades, in feet (4, 6). **thick** - blades per square foot (28). **stiff** - 100 stands straight up, 0 droops (80). **dry** - towards straw (0). **dark** - a deeper green (0). **seed** - another pattern of patches.

## Example

```
grass.cover = 30;
grass.patch = 90;
grass.low = 4;
grass.high = 6;
grass.dark = 25;
```

## See also

[cell](cell.md) · [wind](wind.md)

---
[Contents](../00_contents.md)
