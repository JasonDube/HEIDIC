# while

**Flow** · Built (step 1, Dec 13 2026)

```
while CONDITION { ... }
```

Runs the block again and again while the condition is not 0. `while true` repeats forever. A loop that should run once a frame needs a `wait` inside it.

## Remarks

- Brackets around the condition are allowed but not needed: `while (n < 10)`.
- A loop with no `wait` that runs too long is stopped (2 million steps), with a red line naming the file and line. The game keeps running.

## Example

```
while my.y < 100 {      // rise to 100 ft
    my.y += 5 * dt;
    wait(1);
}
```

## See also

[wait](wait.md) · [break](break.md) · [if](if.md)

---
[Contents](../00_contents.md)
