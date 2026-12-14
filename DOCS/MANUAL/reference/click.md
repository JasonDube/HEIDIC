# click

**Keys, mouse and player** · Built (step 1, Dec 13 2026)

```
on click { ... }
```

Runs when the left mouse button is pressed while the dot in the middle of the screen is on my object's box (the nearest one, if several are in line). Inside, `you` is the player and `hit.x/y/z` is the spot clicked, in feet.

## Remarks

- Only in an action: it needs an object to click on.
- Any distance counts; check you.x / you.z to need the player close.

## Example

```
action door() {
    on click { my.pan += 90; }
    while true { wait(1); }
}
```

## See also

[on](on.md) · [you](you.md) · [hit.x hit.y hit.z](hit_xyz.md) · [player](player.md)

---
[Contents](../00_contents.md)
