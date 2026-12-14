# my.passable

**Events** · Built (step 1, Dec 13 2026)

```
my.passable = true;
```

For ghosts, trigger zones, effects. `false` (the start) means solid. A passable object with an action still gets `on hit` when the player walks through it: that's a pickup.

## Example

```
action ghost() {
    my.passable = true;
}
```

## See also

[move](move.md) · [hit](hit.md)

---
[Contents](../00_contents.md)
