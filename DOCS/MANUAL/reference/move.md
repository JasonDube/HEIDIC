# move

**Events** · Built (step 1, Dec 13 2026)

```
move(forward, sideways, up)
```

Distances in feet, along the way my object faces (`my.pan`). It stops at the first object or part of the cell in the way, and that stop fires `on hit` (or `on blocked`). Returns how far it got: less than asked means it was stopped.

## Remarks

- Objects with my.passable = true are moved through, with no hit.

## Example

```
action bullet_fly() {
    while true {
        move(60 * dt, 0, 0);   // 60 feet a second
        wait(1);
    }
}
```

## See also

[hit](hit.md) · [blocked](blocked.md) · [my.passable](my_passable.md)

---
[Contents](../00_contents.md)
