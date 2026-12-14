# physics

**Physics** · Built (step 1, Dec 13 2026)

```
physics(my);   physics(my, box | ball | still | off);
```

Its own shape when none is given; box and ball are simpler shapes for physics to use. still makes it solid without moving. While physics has it, my.x and the rest can be read but not set - push it instead.

## Remarks

- The cell's floor and walls are solid already.
- Everything physics moved is put back when Play ends.

## Example

```
physics(my);
my.bounce = 30;
```

## See also

[push](push.md) · [my.mass](my_mass.md) · [ragdoll](ragdoll.md)

---
[Contents](../00_contents.md)
