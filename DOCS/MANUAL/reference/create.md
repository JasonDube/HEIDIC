# create

**Events** · Built (step 1, Dec 13 2026)

```
create(MODEL, x, y, z, ACTION);
```

Makes a new object from a model declared at the top of a file (`model bullet = "bullet.glb";`) at x, y, z (feet), facing the way its creator faces, and starts ACTION on it. In that action, `you` is the creator.

## Remarks

- Created objects belong to Play only: when Play ends they're gone.
- A created object never hits its creator.

## Example

```
create(bullet, my.x, my.y + 5, my.z, bullet_fly);
```

## See also

[model](model.md) · [you](you.md) · [move](move.md)

---
[Contents](../00_contents.md)
