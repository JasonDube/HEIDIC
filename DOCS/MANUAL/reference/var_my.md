# var my.

**Declarations** · Built (step 1, Dec 13 2026)

```
var my.NAME = VALUE;
```

Replaces GameStudio's `define NAME skill1`. Every object gets its own copy, starting at the declared value. Using a `my.` value that was never declared is a mistake, shown in red with a "did you mean" guess.

## Remarks

- Built-in values (x y z pan tilt roll scale ambient visible) can't be declared again.

## Example

```
var my.health = 100;

action enemy() {
    while my.health > 0 { wait(1); }
    remove(my);
}
```

## See also

[var](var.md) · [my](my.md)

---
[Contents](../00_contents.md)
