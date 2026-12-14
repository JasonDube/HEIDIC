# animate

**Animation** · Built (step 1, Dec 13 2026)

```
animate("NAME", PERCENT);
```

The script sets the frame itself, as GameStudio's ent_animate did. Blends smoothly between frames. Stops any play_anim or loop_anim on my object.

## Example

```
let p = 0;
while p < 100 { animate("head", p); p += 40 * dt; wait(1); }
```

## See also

[play_anim](play_anim.md)

---
[Contents](../00_contents.md)
