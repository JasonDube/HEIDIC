# distance

**Keys, mouse and player** · Built (step 1, Dec 13 2026)

```
distance(A, B)
```

The straight-line distance (x, y and z together) between two of `my`, `you` and `player`, in feet. `distance(you, my)` and `distance(my, you)` are the same. It measures from each object's middle point, and from where the player's feet are.

## Remarks

- A or B missing at that moment (no you here) stops the task with a red line.

## Example

```
on click {
    if distance(you, my) < 8 { my.pan += 90; }   // opens only from within 8 feet
}
```

## See also

[player](player.md) · [you](you.md) · [my](my.md) · [click](click.md)

---
[Contents](../00_contents.md)
