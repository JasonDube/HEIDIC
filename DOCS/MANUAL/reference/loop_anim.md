# loop_anim

**Animation** · Built (step 1, Dec 13 2026)

```
loop_anim("NAME");   loop_anim("NAME", SPEED);
```

For walking, running, idling. The clip animates in place; move carries the object. Calling it again with the same clip and a new speed carries on at the new speed.

## Example

```
loop_anim("walk");
while true { move(5 * dt, 0, 0); wait(1); }
```

## See also

[play_anim](play_anim.md) · [move](move.md)

---
[Contents](../00_contents.md)
