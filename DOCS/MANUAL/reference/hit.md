# hit

**Events** · Built (step 1, Dec 13 2026)

```
on hit { ... }
```

Happens when an object moved with `move` touches another object. Both get it: each one's `on hit` runs, with `you` as the other. Once per touch, not every frame they stay touching. Inside the block, `hit.x/y/z` is where they touched.

## Remarks

- Only move makes hits: setting my.x jumps without touching anything.
- An object never hits the object that created it.
- The player walking into an object with an action also gives it hit, with you = the player (a coin to pick up).

## Example

```
on hit {
    remove(you);    // the bullet is used up
}
```

## See also

[on](on.md) · [hit.x hit.y hit.z](hit_xyz.md) · [move](move.md) · [you](you.md) · [my.passable](my_passable.md)

---
[Contents](../00_contents.md)
